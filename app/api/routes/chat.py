from fastapi import APIRouter

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import chat_with_history

router = APIRouter()


@router.post("", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    answer = await chat_with_history(request.session_id, request.message)
    return ChatResponse(session_id=request.session_id, answer=answer)
