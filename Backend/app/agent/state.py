from typing import Optional
from typing_extensions import TypedDict


class AgentState(TypedDict):
    """
    State shared across the LangGraph workflow.
    """

    # Input
    user_id: str
    question: str
    doc_type: str
    
    # Router
    route: Optional[str]

    # RAG
    context: Optional[str]

    # Tool Output
    tool_result: Optional[str]

    # Final LLM Response
    answer: Optional[str]