import anyio

from app.agent.graph import agent_graph


class ChatService:

    @staticmethod
    def _ask_sync(*, user_id: str, question: str, doc_type: str) -> dict:
        initial_state = {
            "user_id": str(user_id),
            "question": question,
            "doc_type": doc_type,
            "route": None,
            "context": None,
            "tool_result": None,
            "answer": None,
        }

        final_state = agent_graph.invoke(initial_state)

        return {
            "answer": final_state["answer"],
            "route_taken": final_state["route"],
        }

    @staticmethod
    def ask(*, user_id: str, question: str, doc_type: str) -> dict:
        """Synchronous entry point, preserved for any non-async callers."""
        return ChatService._ask_sync(
            user_id=user_id,
            question=question,
            doc_type=doc_type,
        )

    @staticmethod
    async def ask_async(*, user_id: str, question: str, doc_type: str) -> dict:
        """
        FIX: app/api/v1/chat.py declares `async def chat(...)` but was calling
        this service's blocking, synchronous work directly. `agent_graph.invoke`
        makes multiple synchronous network calls to Groq and to the local FAISS
        index - each one can take hundreds of milliseconds to a few seconds.
        Calling that directly from an `async def` route blocks FastAPI's single
        event loop for the whole duration, so no other request (on any route,
        for any user) can make progress while one chat call is in flight. That
        turns what should be a concurrent API into an effectively
        single-request-at-a-time one under load.

        `anyio.to_thread.run_sync` runs the blocking call in a worker thread
        so the event loop stays free. The public return shape/contract is
        unchanged.
        """
        return await anyio.to_thread.run_sync(
            lambda: ChatService._ask_sync(
                user_id=user_id,
                question=question,
                doc_type=doc_type,
            )
        )
