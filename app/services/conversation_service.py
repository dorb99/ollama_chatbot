from app.repositories.conversation_repo import (
    get_conversation,
    save_message,
    start_conversation,
)
from app.services.context_cache import (
    get_cached_history,
    set_cached_history,
)


class ConversationService:
    """Class for conversation persistence through the MongoDB repository with Redis cache."""

    def create_conversation(self, user_id: str) -> str:
        """Start a new conversation and return its ID."""
        return start_conversation(user_id)

    def add_message(
        self, conversation_id: str, role: str, content: str, user_id: str
    ) -> None:
        """Save a single message to an existing conversation."""
        save_message(role, content, conversation_id)
        # Refresh cache with latest from MongoDB so it stays populated
        messages = get_conversation(conversation_id, user_id)
        if messages is not None:
            set_cached_history(conversation_id, user_id, messages)

    def get_history(self, conversation_id: str, user_id: str) -> list[dict]:
        """Return the message history for a conversation (Redis cache-aside, MongoDB fallback)."""
        cached = get_cached_history(conversation_id, user_id)
        if cached is not None:
            return cached

        messages = get_conversation(conversation_id, user_id)
        if messages is None:
            raise ValueError(f"Conversation {conversation_id} not found")

        set_cached_history(conversation_id, user_id, messages)
        return messages


def get_conversation_service() -> ConversationService:
    return ConversationService()
