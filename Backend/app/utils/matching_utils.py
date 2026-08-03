from collections import defaultdict
from statistics import mean


def distance_to_similarity(distance: float) -> float:
    """
    Convert FAISS L2 distance into a similarity score.
    Range: (0, 1]
    Higher is better.
    """
    return 1 / (1 + distance)


def aggregate_document_scores(matches, total_resume_chunks):
    """
    Aggregate chunk-level matches into document-level scores.
    """

    grouped = defaultdict(
        lambda: {
            "scores": [],
            "resume_chunks": set(),
            "document_chunks": set(),
            "metadata": None,
        }
    )

    for resume_chunk_index, document, distance in matches:

        metadata = document.metadata

        doc = grouped[metadata["document_id"]]

        doc["scores"].append(
            distance_to_similarity(distance)
        )

        doc["resume_chunks"].add(
            resume_chunk_index
        )

        doc["document_chunks"].add(
            metadata["chunk_index"]
        )

        doc["metadata"] = metadata

    ranked = []

    for document_id, data in grouped.items():

        similarities = data["scores"]

        best_similarity = max(similarities)

        average_similarity = mean(similarities)

        resume_coverage = (
            len(data["resume_chunks"])
            / total_resume_chunks
        )

        matched_chunks = len(
            data["document_chunks"]
        )

        final_score = (
            best_similarity * 0.45
            + average_similarity * 0.35
            + resume_coverage * 0.20
        ) * 100

        metadata = data["metadata"]

        ranked.append(
            {
                "document_id": document_id,
                "user_id": metadata["user_id"],
                "file_name": metadata["file_name"],
                "score": round(final_score, 2),
                "best_similarity": round(best_similarity, 3),
                "average_similarity": round(
                    average_similarity,
                    3,
                ),
                "resume_coverage": round(
                    resume_coverage * 100,
                    2,
                ),
                "matched_chunks": matched_chunks,
            }
        )

    ranked.sort(
        key=lambda x: x["score"],
        reverse=True,
    )

    return ranked