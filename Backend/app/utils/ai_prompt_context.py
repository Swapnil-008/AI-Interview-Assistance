from app.schemas.ai_context_schema import AIContext

def build_prompt_context(context: AIContext) -> dict[str, str]:
    return {
        "resume": context.resume_text,
        "job_description": context.job_description_text,
        "overall_fit": context.evaluation.overall_fit,
        "match_score": context.evaluation.match_score,
        "recommendation": context.evaluation.recommendation,
        "matching_skills": ", ".join(context.evaluation.matching_skills),
        "missing_skills": ", ".join(context.evaluation.missing_skills),
        "strengths": "\n".join(context.evaluation.strengths),
        "improvement_areas": "\n".join(context.evaluation.improvement_areas),
    }