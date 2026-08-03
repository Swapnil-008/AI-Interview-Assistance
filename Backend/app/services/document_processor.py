from uuid import UUID

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.services.vector_store import add_documents_to_store

_text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=150,
)

def process_pdf(
    file_path: str,
    user_id: UUID,
    user_role: str,
    document_id: UUID,
    doc_type: str,
    file_name: str,
):
    loader = PyPDFLoader(file_path)

    pages = loader.load()

    chunks = _text_splitter.split_documents(pages)

    if not chunks:
        raise ValueError(
            "No extractable text found in this PDF."
        )

    for idx, chunk in enumerate(chunks):
        chunk.metadata = {
            "user_id": str(user_id),
            "user_role": user_role,
            "document_id": str(document_id),
            "doc_type": doc_type,
            "file_name": file_name,
            "page": chunk.metadata.get("page", 0),
            "chunk_index": idx,
        }

    add_documents_to_store(
        documents=chunks,
        user_id=user_id,
        doc_type=doc_type,
    )

    return len(chunks)