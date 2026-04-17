from fastapi import APIRouter, Depends, HTTPException

from app.core.auth import get_current_user
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import get_chat_service

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("/", response_model=ChatResponse)
def chat(
    request: ChatRequest,
    current_user: dict = Depends(get_current_user),
) -> ChatResponse:
    """Chat endpoint with Ollama. Requires authentication. Sends a new conversation ID if none is provided."""
    try:
        ai_service = get_chat_service()
        user_id = str(current_user["_id"])

        conversation_id = request.conversation_id
        if conversation_id is None:
            conversation_id = ai_service.start_conversation(user_id)

        reply = ai_service.chat(request.message, conversation_id, user_id)

        return ChatResponse(conversation_id=conversation_id, response=reply)

    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e)) from e
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e)) from e
