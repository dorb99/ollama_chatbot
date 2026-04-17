from typing import Any
from datetime import datetime, timezone
from bson import ObjectId


def message_doc(role: str, content: str, conv_id: ObjectId) -> dict[str, Any]:
    """Create the message document for MongoDB"""
    return {
        "conversation_id": conv_id,
        "role": role,
        "content": content,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }


def conversation_doc(user_id: str | None = None) -> dict[str, Any]:
    """Create the conversation document for MongoDB"""
    doc: dict[str, Any] = {
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }
    if user_id is not None:
        doc["user_id"] = user_id
    return doc


def user_doc(username: str, email: str, hashed_password: str) -> dict[str, Any]:
    """Create the user document for MongoDB"""
    return {
        "username": username,
        "email": email,
        "hashed_password": hashed_password,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
