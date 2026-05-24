# AI Integration FastAPI Starter

A small, cleanly structured FastAPI service demonstrating AI API integration with OpenAI. Built as a learning project and a practical foundation for AI-backed backend development.

## Features

- `POST /summarize` — accepts text, returns an AI-generated summary
- `POST /chat` — stateful conversation with per-session in-memory history

## Tech Stack

- [FastAPI](https://fastapi.tiangolo.com/) — web framework
- [OpenAI Python SDK](https://github.com/openai/openai-python) — AI API client
- [Pydantic v2](https://docs.pydantic.dev/) — data validation and settings
- [uv](https://docs.astral.sh/uv/) — dependency management
- [pytest](https://pytest.org/) + [httpx](https://www.python-httpx.org/) — testing

## Architecture

The project follows a strict layered structure. Each layer has a single responsibility:

| Layer | Path | Responsibility |
|---|---|---|
| Routes | `app/api/routes/` | HTTP request/response only |
| Services | `app/services/` | Business logic |
| Clients | `app/clients/` | OpenAI SDK calls |
| Schemas | `app/schemas/` | Pydantic request/response models |
| Config | `app/core/config.py` | Environment configuration |

No business logic in routes. No SDK calls outside the client layer.

## Project Structure

```
app/
├── api/routes/       # HTTP endpoints
├── clients/          # OpenAI async client
├── core/             # Config (pydantic-settings)
├── schemas/          # Pydantic models
├── services/         # Business logic
└── main.py           # FastAPI app entry point
tests/
├── conftest.py
├── test_chat.py
└── test_summary.py
```

## Setup

**Requirements:** Python 3.13+, [uv](https://docs.astral.sh/uv/)

```bash
# Install dependencies
uv sync

# Create environment file
cp .env.example .env
```

Open `.env` and set your OpenAI API key:

```
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4.1-mini
```

## Run

```bash
uv run uvicorn app.main:app --reload
```

Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Example Requests

**Summary:**
```bash
curl -X POST http://127.0.0.1:8000/summarize \
  -H "Content-Type: application/json" \
  -d '{"text": "FastAPI is a modern Python web framework for building APIs with automatic validation and interactive documentation."}'
```

**Chat:**
```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"session_id": "user-1", "message": "What is the capital of France?"}'

# Follow-up in the same session
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"session_id": "user-1", "message": "And what language do they speak there?"}'
```

## Tests

```bash
uv run pytest -v
```

Tests mock the OpenAI call used by the service layer and do not make real API calls.

## Notes

Chat history is stored in memory. Sessions are lost on server restart and are not suitable for production use. For persistence, replace the in-memory dict in `chat_service.py` with a database or cache layer.
