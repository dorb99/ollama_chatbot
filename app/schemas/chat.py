"""Chat AI API Schemas"""

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """Request body for the POST /chat"""

    message: str = Field(..., min_length=1, max_length=5000)
    conversation_id: str | None = Field(
        default=None,
        description="Existing conversation ID. Omit to start a new conversation.",
    )


class ChatResponse(BaseModel):
    """Response for the POST /chat"""

    conversation_id: str
    response: str
