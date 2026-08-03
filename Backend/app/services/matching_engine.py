import logging

from app.services.vector_store import (
    embed_texts,
    load_or_create_vector_store,
    search_with_scores_by_vector,
)

logger = logging.getLogger(__name__)


class MatchingEngine:
    """
    Low-level semantic matching engine.

    Responsible only for retrieving and aggregating semantic matches.
    """

    @staticmethod
    def retrieve_matches(
        source_chunks,
        target_doc_type: str,
        k: int = 30,
    ):
        if not source_chunks:
            return []

        # FIX #1 - batch embeddings: previously each chunk was embedded with
        # its own embed_text() call inside this loop (N sequential calls to
        # the embedding model for N chunks). embed_texts() sends all chunk
        # texts to the embedding model in a single batched call, which is
        # significantly faster for local sentence-transformers models since
        # the forward pass is vectorized across the batch.
        embeddings = embed_texts(
            [chunk.page_content for chunk in source_chunks]
        )

        # FIX #2 - load the target FAISS index once instead of once per
        # chunk. Previously search_with_scores_by_vector() called
        # load_or_create_vector_store() internally on every invocation, so
        # matching a 10-chunk resume re-read/deserialized the same
        # unchanged index from disk 10 times. We load it once here and pass
        # the already-loaded store into each search call.
        target_store = load_or_create_vector_store(target_doc_type)

        if target_store is None:
            logger.info("%s store not found", target_doc_type)
            return []

        all_matches = []

        for resume_chunk_index, embedding in enumerate(embeddings):

            matches = search_with_scores_by_vector(
                embedding=embedding,
                doc_type=target_doc_type,
                k=k,
                store=target_store,
            )

            # Keep only the best chunk per document
            best_per_document = {}

            for document, score in matches:
                document_id = document.metadata["document_id"]

                if (
                    document_id not in best_per_document
                    or score < best_per_document[document_id][1]
                ):
                    best_per_document[document_id] = (document, score)

            for document, score in best_per_document.values():
                all_matches.append((resume_chunk_index, document, score))

        return all_matches
