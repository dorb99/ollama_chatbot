# Docker Cheat Sheet – Ollama Chat

**One container (app only).** Ollama, MongoDB, Redis run on localhost.

---

## Before Running Docker

Start these on your PC:
- **Ollama** (port 11434)
- **MongoDB** (port 27017)
- **Redis** (port 6379)

---

## Build

| Command | Description |
|---------|-------------|
| `docker build -t ollama-chat .` | Build image |
| `docker compose build` | Build via compose |
| `docker compose build --no-cache` | Build without cache |

---

## Run

| Command | Description |
|---------|-------------|
| `docker compose up` | Start app (connects to localhost services) |
| `docker compose up -d` | Start in background |
| `docker compose up --build` | Build and start |
| `docker run -p 8000:8000 ollama-chat` | Run image directly |

---

## Stop

| Command | Description |
|---------|-------------|
| `docker compose down` | Stop and remove container |
| `docker stop ollama-chat-app` | Stop container |

---

## Logs & Debug

| Command | Description |
|---------|-------------|
| `docker compose logs -f` | Follow app logs |
| `docker compose ps` | List containers |
| `docker exec -it ollama-chat-app bash` | Shell into container |

---

## Quick Start

```bash
# 1. Start Ollama, MongoDB, Redis on your machine

# 2. From project folder
cd ollama_chat
docker compose up --build -d

# 3. API: http://localhost:8000
#    Docs: http://localhost:8000/docs

# 4. Stop
docker compose down
```

---

## Change Hosts / Ports

Edit `docker-compose.yml` → `environment`:

| Service | Env var | Default |
|---------|---------|---------|
| MongoDB | `MONGODB_URI` | `mongodb://host.docker.internal:27017` |
| Redis | `REDIS_URL` | `redis://host.docker.internal:6379/0` |
| Ollama | `OLLAMA_BASE_URL` | `http://host.docker.internal:11434` |
