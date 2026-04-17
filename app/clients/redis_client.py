import redis

from app.config import settings

_redis_client: redis.Redis | None = None


def init_redis() -> None:
    """Initialize the Redis connection."""
    global _redis_client
    _redis_client = redis.from_url(settings.REDIS_URL)


def get_redis() -> redis.Redis:
    """Get the Redis client. Raises RuntimeError if not initialized."""
    if _redis_client is None:
        raise RuntimeError("Redis not initialized")
    return _redis_client
