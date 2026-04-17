from pymongo.errors import DuplicateKeyError, PyMongoError

from app.clients.mongo_client import get_db
from app.models.mongo_models import user_doc

USERS = "users"


def create_user(username: str, email: str, hashed_password: str) -> dict:
    """Create a new user. Raises ValueError if email already exists."""
    try:
        db = get_db()
        doc = user_doc(username, email, hashed_password)
        result = db[USERS].insert_one(doc)
        doc["_id"] = result.inserted_id
        return doc
    except DuplicateKeyError as e:
        raise ValueError(f"Email {email} already registered") from e
    except PyMongoError as e:
        raise RuntimeError(f"Failed to create user: {e}") from e


def get_user_by_email(email: str) -> dict | None:
    """Get a user by email, or None if not found."""
    try:
        db = get_db()
        return db[USERS].find_one({"email": email})
    except PyMongoError as e:
        raise RuntimeError(f"Failed to fetch user: {e}") from e


def get_user_by_id(user_id: str) -> dict | None:
    """Get a user by _id string, or None if not found."""
    from bson import ObjectId
    from bson.errors import InvalidId

    try:
        oid = ObjectId(user_id)
    except (InvalidId, TypeError):
        return None

    try:
        db = get_db()
        return db[USERS].find_one({"_id": oid})
    except PyMongoError as e:
        raise RuntimeError(f"Failed to fetch user: {e}") from e
