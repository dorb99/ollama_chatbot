from fastapi import APIRouter, HTTPException, status

from app.core.security import create_access_token, hash_password, verify_password
from app.repositories.user_repo import create_user, get_user_by_email
from app.schemas.auth import Token, UserCreate, UserLogin

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=Token)
def register(body: UserCreate) -> Token:
    """Register a new user and return a JWT."""
    existing = get_user_by_email(body.email)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered",
        )

    try:
        hashed = hash_password(body.password)
        user = create_user(body.username, body.email, hashed)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered",
        )
    user_id = str(user["_id"])
    token = create_access_token(data={"sub": user_id})
    return Token(access_token=token)


@router.post("/login", response_model=Token)
def login(body: UserLogin) -> Token:
    """Authenticate user and return a JWT."""
    user = get_user_by_email(body.email)
    if not user or not verify_password(body.password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )
    user_id = str(user["_id"])
    token = create_access_token(data={"sub": user_id})
    return Token(access_token=token)
