from unittest.mock import AsyncMock

import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app


@pytest.fixture
def mock_generate(mocker):
    return mocker.patch(
        "app.services.chat_service.generate_chat_response",
        new_callable=AsyncMock,
        return_value="Mocked answer.",
    )


async def test_chat_returns_mocked_answer(mock_generate):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post(
            "/chat",
            json={"session_id": "test-session-1", "message": "Hello"},
        )
    assert response.status_code == 200
    data = response.json()
    assert data["answer"] == "Mocked answer."
    assert data["session_id"] == "test-session-1"


async def test_chat_empty_session_id_returns_422():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post("/chat", json={"session_id": "", "message": "Hello"})
    assert response.status_code == 422


async def test_chat_empty_message_returns_422():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post("/chat", json={"session_id": "test-session-2", "message": ""})
    assert response.status_code == 422
