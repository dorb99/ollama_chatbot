import json

from app.clients.redis_client import get_redis

KEY_PREFIX = "conv:"
DEFAULT_TTL = 3600


def get_cached_history(conversation_id: str, user_id: str) -> list[dict] | None:
    """Get conversation history from Redis. Returns None on miss, wrong user, or error (fail open)."""
    try:
        r = get_redis()
        key = f"{KEY_PREFIX}{conversation_id}"
        data = r.get(key)
        if data is None:
            return None
        parsed = json.loads(data)
        if parsed.get("user_id") != user_id:
            return None
        return parsed.get("messages", [])
    except Exception:
        return None


def set_cached_history(
    conversation_id: str, user_id: str, history: list[dict], ttl: int = DEFAULT_TTL
) -> None:
    """Store conversation history in Redis with TTL. Fails silently on error."""
    try:
        r = get_redis()
        key = f"{KEY_PREFIX}{conversation_id}"
        payload = {"user_id": user_id, "messages": history}
        r.setex(key, ttl, json.dumps(payload))
    except Exception:
        pass
