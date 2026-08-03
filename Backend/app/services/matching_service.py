from uuid import UUID

from app.services.matching_engine import MatchingEngine
from app.services.vector_store import (
    get_all_chunks_for_document,
    get_all_chunks_for_user,
)
from app.utils.matching_utils import aggregate_document_scores


class MatchingService:

    @staticmethod
    def find_matches(
        *,
        source_chunks: list,
        target_doc_type: str,
        top_k: int = 5,
    ):
        """
        Generic matching pipeline.

        Accepts source chunks and returns the best matching target documents.
        """

        print("=" * 50)
        print("Source chunks:", len(source_chunks))

        if not source_chunks:
            return []

        matches = MatchingEngine.retrieve_matches(
            source_chunks=source_chunks,
            target_doc_type=target_doc_type,
            k=30,
        )

        ranked = aggregate_document_scores(
            matches,
            len(source_chunks),
        )

        return ranked[:top_k]

    @staticmethod
    def find_matching_jobs(
        user_id: UUID,
        top_k: int = 5,
    ):
        source_chunks = get_all_chunks_for_user(
            user_id=user_id,
            doc_type="RESUME",
        )

        return MatchingService.find_matches(
            source_chunks=source_chunks,
            target_doc_type="JOB_DESCRIPTION",
            top_k=top_k,
        )

    @staticmethod
    def find_matching_candidates(
        document_id: UUID,
        top_k: int = 5,
    ):
        source_chunks = get_all_chunks_for_document(
            document_id=document_id,
            doc_type="JOB_DESCRIPTION",
        )

        return MatchingService.find_matches(
            source_chunks=source_chunks,
            target_doc_type="RESUME",
            top_k=top_k,
        )