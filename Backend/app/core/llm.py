from langchain_groq import ChatGroq

from app.core.config import settings

# Single shared LLM client for the whole app.
#
# Previously THREE separate ChatGroq clients were constructed in different
# modules (app/core/llm.py, app/agent/graph.py, app/services/evaluation_service.py),
# each with its own hardcoded model name ("llama-3.3-70b-versatile" in two
# places, settings.GROQ_MODEL in another). That meant:
#   - the model actually used for routing/RAG answers vs. evaluation vs.
#     resume/interview/roadmap generation could silently drift out of sync,
#   - every client repeats connection/client construction overhead,
#   - there was no single place to tune shared generation params
#     (max_tokens, timeout, retries) for cost/latency control.
#
# All services should import `structured_llm` from here instead of
# constructing their own ChatGroq(...) instance for structured outputs.
structured_llm = ChatGroq(
    api_key=settings.GROQ_API_KEY,
    model=settings.GROQ_STRUCTURED_MODEL,
    temperature=0,
    max_tokens=1024,      # hard cap so a runaway completion can't blow up
                           # token spend/latency on any endpoint
    timeout=30,            # fail fast instead of hanging a request thread
    max_retries=2,
)

# Backward-compatible alias for older imports that still expect `llm`.
llm = structured_llm

# A slightly warmer variant for the conversational chat agent, where a bit
# of latitude in phrasing is fine. Kept as a real ChatGroq instance (rather
# than llm.bind(temperature=...)) because callers need BaseChatModel-only
# methods such as .bind_tools(), which a RunnableBinding does not proxy.
# Still centralized here -- one place, one model name, one timeout policy --
# instead of being re-instantiated inside app/agent/graph.py as it was before.
chat_llm = ChatGroq(
    api_key=settings.GROQ_API_KEY,
    model=settings.GROQ_MODEL,
    temperature=0.2,
    max_tokens=1024,
    timeout=30,
    max_retries=2,
)


def get_llm() -> ChatGroq:
    """Accessor kept for parity with services that prefer a function call
    (e.g. for easier mocking in tests) rather than importing the module
    level singleton directly."""
    return structured_llm
