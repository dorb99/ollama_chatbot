from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    """Request body for POST /auth/register"""

    username: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    password: str = Field(..., min_length=1, max_length=128)


class UserLogin(BaseModel):
    """Request body for POST /auth/login"""

    email: EmailStr
    password: str = Field(..., min_length=1)


class Token(BaseModel):
    """Response for login/register"""

    access_token: str
    token_type: str = "bearer"
