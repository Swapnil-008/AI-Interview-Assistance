from fastapi import APIRouter, Depends

from app.api.deps import get_current_user
from app.schemas.chat import (
    ChatRequest,
    ChatResponse,
)
from app.services.chat_service import ChatService

router = APIRouter(
    prefix="/chat",
    tags=["Chat"],
)


@router.post(
    "",
    response_model=ChatResponse,
)
async def chat(
    request: ChatRequest,
    current_user=Depends(get_current_user),
):
    # FIX: use ask_async (thread-offloaded) instead of the blocking ChatService.ask
    # so this coroutine doesn't stall the event loop for other requests. See
    # ChatService.ask_async for details.
    result = await ChatService.ask_async(
        user_id=current_user.id,
        question=request.question,
        doc_type=request.doc_type,
    )

    return ChatResponse(
        answer=result["answer"],
        route_taken=result["route_taken"],
    )
