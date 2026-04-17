from pymongo import MongoClient
from pymongo.database import Database
from app.config import settings

_client: MongoClient | None = None
_db: Database | None = None


def init_database() -> None:
    global _client, _db
    uri = settings.MONGODB_URI

    _client = MongoClient(uri)
    _db = _client.get_database("chatbot")

    # Ensure unique index on users.email
    _db["users"].create_index("email", unique=True)


def get_db() -> Database:
    if _db is None:
        raise RuntimeError("MongoDB not initialized")
    return _db
