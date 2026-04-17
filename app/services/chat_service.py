import ollama
from ollama import ChatResponse

from app.config import settings
from app.services.conversation_service import get_conversation_service


class ChatService:
    """Handles chat logic with conversation persistence."""

    def __init__(self) -> None:
        self._ollama = ollama.Client(host=settings.OLLAMA_BASE_URL)
        self._model = settings.OLLAMA_MODEL
        self._conversation_service = get_conversation_service()

    def start_conversation(self, user_id: str) -> str:
        """Create a new conversation and return its ID."""
        return self._conversation_service.create_conversation(user_id)

    def chat(self, message: str, conversation_id: str, user_id: str) -> str:
        """Send a user message, persist it, call the LLM, persist the reply, and return it."""
        history = self._conversation_service.get_history(conversation_id, user_id)

        self._conversation_service.add_message(
            conversation_id, "user", message, user_id
        )

        prompt = self._build_prompt(message, history)

        try:
            response: ChatResponse = self._ollama.chat(
                model=self._model, messages=prompt
            )
            assistant_reply = response["message"]["content"]
        except Exception as e:
            raise RuntimeError(f"Ollama request failed: {e}") from e

        self._conversation_service.add_message(
            conversation_id, "assistant", assistant_reply, user_id
        )

        return assistant_reply

    def _build_prompt(self, message: str, history: list[dict]) -> list[dict]:
        """Build the messages list from conversation history + new user message."""
        prompt: list[dict] = [
            {"role": msg["role"], "content": msg["content"]} for msg in history
        ]
        prompt.append({"role": "user", "content": message})
        return prompt


def get_chat_service() -> ChatService:
    return ChatService()
