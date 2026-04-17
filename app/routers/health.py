from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health")
def health() -> dict:
    """Basic Health endpoint"""
    return {"status": "ok"}
