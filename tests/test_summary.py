from unittest.mock import AsyncMock

import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app


@pytest.fixture
def mock_generate(mocker):
    return mocker.patch(
        "app.services.summary_service.generate_chat_response",
        new_callable=AsyncMock,
        return_value="Mocked summary.",
    )


async def test_summary_returns_mocked_summary(mock_generate):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post(
            "/summarize",
            json={"text": "FastAPI is a great web framework for building APIs quickly."},
        )
    assert response.status_code == 200
    assert response.json()["summary"] == "Mocked summary."


async def test_summary_short_text_returns_422():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post("/summarize", json={"text": "Too short"})
    assert response.status_code == 422
