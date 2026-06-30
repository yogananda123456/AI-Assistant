# Enterprise AI Support Assistant

AI-powered enterprise support platform that uses Retrieval-Augmented Generation (RAG) to resolve customer issues, analyze documentation, and streamline technical support workflows.

## Phase 1: Project Setup

### Running locally

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Start the app:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

3. Open:

```
http://localhost:8000/
```

### Docker Compose

```bash
docker compose up --build
```

### Endpoints

- `GET /` - returns a hello message
- `GET /health` - health check

## Current structure

- `app/main.py`
- `app/api/routes.py`
- `app/config.py`
- `app/database.py`
- `Dockerfile`
- `docker-compose.yml`
- `requirements.txt`
