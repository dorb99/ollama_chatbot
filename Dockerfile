FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . . 

ENV MONGODB_URI=mongodb://host.docker.internal:27017
ENV REDIS_URL=redis://host.docker.internal:6379/0
ENV OLLAMA_BASE_URL=http://host.docker.internal:11434 

EXPOSE 8000

CMD ["uvicorn", "app.main:app","--host", "0.0.0.0","--port", "8000"]
