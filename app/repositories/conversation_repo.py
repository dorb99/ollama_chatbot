from bson import ObjectId
from bson.errors import InvalidId
from pymongo.errors import PyMongoError

from app.clients.mongo_client import get_db
from app.models.mongo_models import conversation_doc, message_doc

CONVERSATIONS = "conversations"
MESSAGES = "messages"


def start_conversation(user_id: str) -> str:
    """Create a new conversation document and return its ID."""
    try:
        db = get_db()
        doc = conversation_doc(user_id=user_id)
        result = db[CONVERSATIONS].insert_one(doc)
        return str(result.inserted_id)
    except PyMongoError as e:
        raise RuntimeError(f"Failed to create conversation: {e}") from e


def save_message(role: str, content: str, conversation_id: str) -> None:
    """Persist a message and update the conversation's updated_at timestamp."""
    try:
        conv_oid = ObjectId(conversation_id)
    except (InvalidId, TypeError) as e:
        raise ValueError(f"Invalid conversation_id: {conversation_id}") from e

    try:
        db = get_db()
        msg = message_doc(role, content, conv_oid)
        db[MESSAGES].insert_one(msg)

        db[CONVERSATIONS].update_one(
            {"_id": conv_oid},
            {"$set": {"updated_at": msg["created_at"]}},
        )
    except PyMongoError as e:
        raise RuntimeError(f"Failed to save message: {e}") from e


def get_conversation(conversation_id: str, user_id: str) -> list[dict] | None:
    """Get all messages in a conversation, sorted by creation time. Returns None if not found or user does not own it."""
    try:
        conv_oid = ObjectId(conversation_id)
    except (InvalidId, TypeError) as e:
        raise ValueError(f"Invalid conversation_id: {conversation_id}") from e

    try:
        db = get_db()

        conv = db[CONVERSATIONS].find_one({"_id": conv_oid, "user_id": user_id})
        if not conv:
            return None

        cursor = (
            db[MESSAGES]
            .find(
                {"conversation_id": conv_oid},
            )
            .sort("created_at", 1)
        )

        return [{"role": m["role"], "content": m["content"]} for m in cursor]
    except PyMongoError as e:
        raise RuntimeError(f"Failed to fetch conversation: {e}") from e
