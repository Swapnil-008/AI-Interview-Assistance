from uuid import UUID

from sqlalchemy.orm import Session

from app.models.job_analysis import JobAnalysis


class JobAnalysisRepository:

    @staticmethod
    def get_by_job_document(
        db: Session,
        *,
        candidate_id: UUID,
        job_document_id: UUID,
    ) -> JobAnalysis | None:
        return (
            db.query(JobAnalysis)
            .filter(
                JobAnalysis.candidate_id == candidate_id,
                JobAnalysis.job_document_id == job_document_id,
            )
            .first()
        )

    @staticmethod
    def create(
        db: Session,
        *,
        candidate_id: UUID,
        job_document_id: UUID,
        resume_version: int = 1,
        job_version: int = 1,
    ) -> JobAnalysis:

        analysis = JobAnalysis(
            candidate_id=candidate_id,
            job_document_id=job_document_id,
            resume_version=resume_version,
            job_version=job_version,
        )

        db.add(analysis)
        db.commit()
        db.refresh(analysis)

        return analysis

    @staticmethod
    def save_evaluation(
        db: Session,
        analysis: JobAnalysis,
        evaluation: dict,
    ):

        analysis.evaluation = evaluation

        db.commit()
        db.refresh(analysis)

    @staticmethod
    def save_resume_suggestions(
        db: Session,
        analysis: JobAnalysis,
        suggestions: dict,
    ):

        analysis.resume_suggestions = suggestions

        db.commit()
        db.refresh(analysis)

    @staticmethod
    def save_interview_questions(
        db: Session,
        analysis: JobAnalysis,
        questions: dict,
    ):

        analysis.interview_questions = questions

        db.commit()
        db.refresh(analysis)

    @staticmethod
    def save_skill_gap(
        db: Session,
        analysis: JobAnalysis,
        skill_gap: dict,
    ):

        analysis.skill_gap = skill_gap

        db.commit()
        db.refresh(analysis)

    @staticmethod
    def save_learning_roadmap(
        db: Session,
        analysis: JobAnalysis,
        roadmap: dict,
    ):

        analysis.learning_roadmap = roadmap

        db.commit()
        db.refresh(analysis)