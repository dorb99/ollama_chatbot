# Ollama Chat API

A FastAPI backend for an AI chatbot, integrating with Ollama (local LLMs), MongoDB for persistence, and Redis for caching.

## Features
- **FastAPI**: High-performance asynchronous REST API.
- **Ollama Integration**: Run models locally (default: tinyllama).
- **Authentication**: JWT-based secure user registration and login.
- **MongoDB**: Persists the chat history and user data.
- **Redis**: Caches recent conversations to improve response times.
- **Docker Compose**: Containerized environment for easy setup.

## Prerequisites
- Docker and Docker Compose
- Optionally, Python 3.12+ if running outside of Docker

## Getting Started

### 1. Clone the repository
```bash
git clone <your-repository-url>
cd ollama_chat
```

### 2. Environment Variables
Copy `.env.example` to `.env` (or configure your own):
```bash
cp .env.example .env
```

Ensure the `.env` settings map correctly for MongoDB, Redis, and Ollama URLs:
```env
MONGODB_URI=mongodb://localhost:27017
REDIS_URL=redis://localhost:6379/0
OLLAMA_BASE_URL=http://localhost:11434
```

### 3. Run directly with Docker Compose
If you already have an Ollama instance running locally (exposing port 11434), you can spin up the application:

```bash
docker-compose up --build
```
This will start:
- App container (FastAPI) on `http://localhost:8000`

Ensure your host `ollama` is accessible from the container or update `docker-compose.yml` accordingly.

### 4. Endpoints
- **Health Check**: `GET /health`
- **Register**: `POST /auth/register` (body: `username`, `email`, `password`)
- **Login**: `POST /auth/login` (body: `email`, `password` -> returns JWT)
- **Chat**: `POST /chat/` (requires Bearer token; body: `message`, `conversation_id`(optional))

### Project Structure
- `app/routers`: FastAPI route handlers (auth, chat, health)
- `app/services`: Business logic and external API communication
- `app/repositories`: Database interactions (MongoDB)
- `app/clients`: Connection clients (MongoDB, Redis)
- `app/models`: Database Document structure/models
- `app/schemas`: Pydantic input/output schemas
- `app/core`: Shared core utilities (Security, Auth)

## Deployment
Refer to `DEPLOYMENT.md` and `DOCKER_CHEATSHEET.md` for extended instructions and cloud deployment strategies.
