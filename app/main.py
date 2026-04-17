from fastapi import FastAPI

from app.clients.mongo_client import init_database
from app.clients.redis_client import init_redis
from app.routers import auth_router, chat_router, health_router


def init_app() -> FastAPI:
    app = FastAPI(
        title="My Ollama Chatbot",
        version="1.0.0",
    )

    app.include_router(auth_router)
    app.include_router(health_router)
    app.include_router(chat_router)

    init_database()
    init_redis()

    return app


app = init_app()
