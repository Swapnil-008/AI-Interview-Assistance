import logging

from langgraph.graph import StateGraph, START, END

from app.agent.state import AgentState
from app.agent.tools import (
    calculator,
    current_time,
    word_count,
)

from app.services.vector_store import get_user_retriever
from app.core.llm import chat_llm  # FIX: reuse the single shared client
                                    # instead of constructing a second
                                    # ChatGroq() here (see app/core/llm.py).

logger = logging.getLogger(__name__)

_tools = [
    calculator,
    current_time,
    word_count,
]

_tools_by_name = {tool.name: tool for tool in _tools}

_llm_with_tools = chat_llm.bind_tools(_tools)

# Max characters of retrieved context we'll ever send to the LLM. RAG
# retrieval returns k chunks of up to ~1000 chars each; without a ceiling a
# pathological query (or a larger k) can balloon the prompt and therefore
# token spend/latency for no quality benefit, since the model only needs
# enough context to answer one question.
_MAX_CONTEXT_CHARS = 4000


def analyze_query(state: AgentState) -> dict:
    """
    Classify the question as 'rag' or 'tool'.

    FIX: this used to send an ~20-line instructional prompt through the
    full chat model for a binary decision, and did not bound the output
    length. We keep the same behavior/contract (state["route"]) but:
      - cap max_tokens on this specific call to a handful of tokens, since
        the only valid outputs are the words "rag" or "tool",
      - return only the changed key instead of the whole state dict, which
        is the idiomatic (and cheaper-to-merge) LangGraph node pattern.
    """

    prompt = f"""You are a routing classifier. Reply with exactly one word.

Reply "tool" if the question asks for a calculation, the current date/time,
or a word count.

Otherwise reply "rag" (the question is about the user's uploaded documents,
e.g. resume, skills, experience, education, job description, interview notes).

Question: {state["question"]}

Answer with exactly one word: rag or tool."""

    response = chat_llm.invoke(prompt, max_tokens=5)

    route = response.content.strip().lower()

    return {"route": "tool" if "tool" in route else "rag"}


def route_after_analysis(state: AgentState) -> str:
    return state["route"]


def use_rag(state: AgentState) -> dict:

    retriever = get_user_retriever(
        user_id=state["user_id"],
        doc_type=state["doc_type"],
        k=4,
    )

    if retriever is None:
        return {"context": "No uploaded documents found."}

    docs = retriever.invoke(state["question"])

    # Deduplicate identical chunks (MMR can still return near-duplicates
    # across overlapping windows) and cap total context length so we never
    # ship more text to the LLM than it can usefully use.
    seen = set()
    pieces = []
    total_len = 0

    for doc in docs:
        content = doc.page_content.strip()

        if not content or content in seen:
            continue

        seen.add(content)

        if total_len + len(content) > _MAX_CONTEXT_CHARS:
            break

        pieces.append(content)
        total_len += len(content)

    context = "\n\n".join(pieces) if pieces else "No relevant content found."

    return {"context": context}


def call_tool(state: AgentState) -> dict:

    try:
        response = _llm_with_tools.invoke(
            [
                (
                    "system",
                    "You only have calculator, current_time and word_count.",
                ),
                (
                    "human",
                    state["question"],
                ),
            ]
        )

    except Exception:
        logger.exception("Tool-routing LLM call failed")
        return {"tool_result": "The tool request could not be processed."}

    if not response.tool_calls:
        return {"tool_result": "No suitable tool found."}

    call = response.tool_calls[0]

    tool = _tools_by_name.get(call["name"])

    if tool is None:
        return {"tool_result": "Requested tool not available."}

    try:
        result = tool.invoke(call["args"])
    except Exception as e:
        logger.warning("Tool '%s' raised an error: %s", call["name"], e)
        result = f"Tool error: {e}"

    return {"tool_result": str(result)}


def generate_answer(state: AgentState) -> dict:

    if state.get("context"):
        source = f"Context:\n\n{state['context']}"
    else:
        source = f"Tool Output:\n\n{state['tool_result']}"

    prompt = f"""You are an AI Interview Assistant.

Rules:
1. Answer ONLY using the supplied information.
2. Never hallucinate.
3. If the answer isn't present, clearly say:
"I couldn't find that information in the uploaded documents."

------------------------
{source}
------------------------

Question:
{state["question"]}

Answer:"""

    response = chat_llm.invoke(prompt)

    return {"answer": response.content}


def build_graph():

    graph = StateGraph(AgentState)

    graph.add_node("analyze_query", analyze_query)
    graph.add_node("use_rag", use_rag)
    graph.add_node("call_tool", call_tool)
    graph.add_node("generate_answer", generate_answer)

    graph.add_edge(START, "analyze_query")

    graph.add_conditional_edges(
        "analyze_query",
        route_after_analysis,
        {
            "rag": "use_rag",
            "tool": "call_tool",
        },
    )

    graph.add_edge("use_rag", "generate_answer")
    graph.add_edge("call_tool", "generate_answer")
    graph.add_edge("generate_answer", END)

    return graph.compile()


agent_graph = build_graph()
