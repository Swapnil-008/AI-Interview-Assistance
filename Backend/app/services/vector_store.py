import logging
import threading
from collections import defaultdict
from pathlib import Path
from uuid import UUID
from typing import List, Tuple

from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parents[2]

VECTOR_STORE_ROOT = BASE_DIR / "vector_store"

VECTOR_STORE_PATHS = {
    "RESUME": VECTOR_STORE_ROOT / "resumes",
    "INTERVIEW_NOTES": VECTOR_STORE_ROOT / "interview_notes",
    "JOB_DESCRIPTION": VECTOR_STORE_ROOT / "job_descriptions",
}

_embedding_model = None
_embedding_model_lock = threading.Lock()

# ---------------------------------------------------------------------------
# In-memory FAISS cache
#
# FIX: previously every single helper in this module (get_user_retriever,
# get_document_retriever, get_all_chunks_for_user/_document, get_document_text,
# search_with_scores_by_vector, ...) called load_or_create_vector_store(),
# which read index.faiss + index.pkl from disk and rebuilt the FAISS object
# from scratch on *every call*. app/services/matching_engine.py makes that
# call once per resume chunk inside a loop, so matching a 10-chunk resume
# against the JOB_DESCRIPTION store re-read the same index from disk 10
# times in a row. For an index with any real amount of data this dominates
# request latency and is pure waste, since the on-disk index does not change
# between those calls.
#
# We cache the loaded FAISS object per doc_type in memory and only reload it
# when the on-disk index file's mtime has changed (i.e. someone uploaded/
# deleted a document since we last loaded it). This keeps the public
# functions' behavior identical - callers still just get a FAISS store or
# None - while removing the redundant disk I/O + index deserialization.
# ---------------------------------------------------------------------------
_store_cache: dict[str, tuple[FAISS, float]] = {}
_store_cache_lock = threading.Lock()

# Per-doc_type write lock.
#
# FIX: add_documents_to_store() previously did load -> mutate -> save_local()
# with no synchronization at all. If two uploads for the same doc_type
# (e.g. two HRs uploading job descriptions, or two candidates uploading
# resumes) land concurrently, both requests load the same on-disk snapshot,
# both mutate their own in-memory copy, and whichever save_local() runs last
# silently overwrites the other's changes - a classic lost-update race that
# would make one user's upload disappear from the index. Serializing writes
# per doc_type (not globally - different doc_types don't conflict) fixes
# this while keeping normal read concurrency.
_write_locks: dict[str, threading.Lock] = defaultdict(threading.Lock)


def get_vector_store_path(doc_type: str) -> Path:
    """
    Returns the correct FAISS directory based on document type.
    """
    if doc_type not in VECTOR_STORE_PATHS:
        raise ValueError(f"Unsupported document type: {doc_type}")

    path = VECTOR_STORE_PATHS[doc_type]
    path.mkdir(parents=True, exist_ok=True)

    return path


def get_embedding_model() -> HuggingFaceEmbeddings:
    global _embedding_model

    if _embedding_model is None:
        with _embedding_model_lock:
            if _embedding_model is None:  # double-checked locking
                logger.info("Loading embedding model...")
                _embedding_model = HuggingFaceEmbeddings(
                    model_name="sentence-transformers/all-MiniLM-L6-v2"
                )

    return _embedding_model


def _index_mtime(store_path: Path) -> float:
    try:
        return (store_path / "index.faiss").stat().st_mtime
    except FileNotFoundError:
        return 0.0


def load_or_create_vector_store(doc_type: str):
    """
    Load the FAISS index corresponding to the document type.
    Returns a cached in-memory instance when the on-disk index hasn't
    changed since it was last loaded.
    """
    store_path = get_vector_store_path(doc_type)

    index_exists = (store_path / "index.faiss").exists() and (
        store_path / "index.pkl"
    ).exists()

    if not index_exists:
        return None

    current_mtime = _index_mtime(store_path)

    cached = _store_cache.get(doc_type)
    if cached is not None and cached[1] == current_mtime:
        return cached[0]

    with _store_cache_lock:
        # Re-check after acquiring the lock in case another thread already
        # refreshed the cache while we were waiting.
        cached = _store_cache.get(doc_type)
        if cached is not None and cached[1] == current_mtime:
            return cached[0]

        store = FAISS.load_local(
            str(store_path),
            get_embedding_model(),
            allow_dangerous_deserialization=True,
        )
        _store_cache[doc_type] = (store, current_mtime)
        return store


def _invalidate_cache(doc_type: str, store: FAISS, store_path: Path) -> None:
    """Persist to disk and refresh the in-memory cache atomically (from the
    caller's perspective) so subsequent reads see the new data immediately
    instead of re-reading a stale mtime and hitting a cache miss/hit race."""
    store.save_local(str(store_path))
    with _store_cache_lock:
        _store_cache[doc_type] = (store, _index_mtime(store_path))


def _delete_existing_document(
    store: FAISS,
    user_id: UUID,
    doc_type: str,
) -> int:
    """
    Delete previous embeddings of the same document type uploaded
    by the same user.
    """
    ids_to_delete = [
        doc_id
        for doc_id, doc in store.docstore._dict.items()
        if doc.metadata.get("user_id") == str(user_id)
        and doc.metadata.get("doc_type") == doc_type
    ]

    if ids_to_delete:
        store.delete(ids_to_delete)

    return len(ids_to_delete)


def add_documents_to_store(
    documents: list[Document],
    user_id: UUID,
    doc_type: str,
):
    store_path = get_vector_store_path(doc_type)
    lock = _write_locks[doc_type]

    with lock:
        # Reload store *inside* the lock so we always mutate the latest
        # on-disk state, even if another request wrote to it just before
        # we acquired the lock.
        store = load_or_create_vector_store(doc_type)

        if store is None:
            store = FAISS.from_documents(documents, get_embedding_model())
        else:
            # Resume & Interview Notes: replace previous embeddings.
            if doc_type != "JOB_DESCRIPTION":
                removed = _delete_existing_document(store, user_id, doc_type)
                logger.info(
                    "Removed %d old chunks for user=%s, doc_type=%s",
                    removed,
                    user_id,
                    doc_type,
                )

            store.add_documents(documents)

        _invalidate_cache(doc_type, store, store_path)

    return store


def get_user_retriever(
    user_id: UUID,
    doc_type: str,
    k: int = 8,
):
    store = load_or_create_vector_store(doc_type)

    if store is None:
        return None

    return store.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k": k,
            "fetch_k": 20,
            "filter": {
                "user_id": str(user_id),
            },
        },
    )


def get_document_retriever(
    doc_type: str,
    k: int = 10,
):
    store = load_or_create_vector_store(doc_type)

    if store is None:
        return None

    return store.as_retriever(
        search_kwargs={
            "k": k,
        },
    )


def get_all_chunks_for_user(
    user_id: UUID,
    doc_type: str,
):
    store = load_or_create_vector_store(doc_type)

    if store is None:
        return []

    return [
        doc
        for doc in store.docstore._dict.values()
        if (
            doc.metadata.get("user_id") == str(user_id)
            and doc.metadata.get("doc_type") == doc_type
        )
    ]


def get_all_chunks_for_document(
    document_id: UUID,
    doc_type: str,
):
    """
    Return all chunks belonging to a specific document.
    """
    store = load_or_create_vector_store(doc_type)

    if store is None:
        return []

    return [
        doc
        for doc in store.docstore._dict.values()
        if (
            doc.metadata.get("document_id") == str(document_id)
            and doc.metadata.get("doc_type") == doc_type
        )
    ]


def embed_text(text: str) -> List[float]:
    """
    Generate an embedding for any input text.
    Used by the matching engine.
    """
    return get_embedding_model().embed_query(text)


def embed_texts(texts: List[str]) -> List[List[float]]:
    """
    Batch-embed multiple texts in a single call.

    FIX: added so callers like MatchingEngine can embed all of a document's
    chunks in one batched call to the embedding model instead of looping
    embed_text() once per chunk. sentence-transformers (and most embedding
    backends) run substantially faster batched than one-at-a-time because
    the underlying model can vectorize the forward pass across the batch.
    """
    if not texts:
        return []

    return get_embedding_model().embed_documents(texts)


def search_with_scores_by_vector(
    embedding: List[float],
    doc_type: str,
    k: int = 20,
    store: FAISS | None = None,
) -> List[Tuple[Document, float]]:
    """
    Search a FAISS index using a precomputed embedding.

    `store` may be passed in by callers that already loaded/cached the
    index (e.g. a matching loop iterating many embeddings against the same
    doc_type) to avoid repeated load_or_create_vector_store() calls. When
    omitted, behavior is unchanged from before (loads via the cache above).

    Returns:
        List[(Document, score)]
    """
    if store is None:
        store = load_or_create_vector_store(doc_type)

    if store is None:
        logger.info("%s store not found", doc_type)
        return []

    return store.similarity_search_with_score_by_vector(
        embedding=embedding,
        k=k,
    )


def get_document_text(
    document_id: UUID,
    doc_type: str,
) -> str:
    store = load_or_create_vector_store(doc_type)

    if store is None:
        logger.info("Store not found for doc_type=%s", doc_type)
        return ""

    chunks = [
        doc
        for doc in store.docstore._dict.values()
        if doc.metadata.get("document_id") == str(document_id)
    ]

    if not chunks:
        return ""

    chunks.sort(key=lambda chunk: chunk.metadata["chunk_index"])

    return "\n\n".join(chunk.page_content for chunk in chunks)


def get_user_document_text(
    user_id: UUID,
    doc_type: str,
) -> str:
    """
    Reconstruct the latest document uploaded by a user.
    """
    store = load_or_create_vector_store(doc_type)

    if store is None:
        return ""

    chunks = [
        doc
        for doc in store.docstore._dict.values()
        if (
            doc.metadata.get("user_id") == str(user_id)
            and doc.metadata.get("doc_type") == doc_type
        )
    ]

    if not chunks:
        return ""

    chunks.sort(key=lambda chunk: chunk.metadata["chunk_index"])

    return "\n\n".join(chunk.page_content for chunk in chunks)
