import pytest
from unittest.mock import AsyncMock, patch

@pytest.mark.asyncio
async def test_ask_success(client, api_key):
    with patch("app.main.ask", new=AsyncMock(return_value="Paris")):
        response = await client.post(
            "/ask",
            json={"text": "The Eiffel Tower is in Paris.", "question": "Where is it?"},
            headers={"X-API-Key": api_key}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["answer"] == "Paris"
        assert "request_id" in data

@pytest.mark.asyncio
async def test_ask_missing_api_key(client):
    response = await client.post(
        "/ask",
        json={"text": "Some text.", "question": "Question?"}
    )
    assert response.status_code == 401

@pytest.mark.asyncio
async def test_ask_invalid_api_key(client):
    response = await client.post(
        "/ask",
        json={"text": "Some text.", "question": "Question?"},
        headers={"X-API-Key": "wrong-key"}
    )
    assert response.status_code == 401

@pytest.mark.asyncio
async def test_ask_empty_text(client, api_key):
    response = await client.post(
        "/ask",
        json={"text": "", "question": "Question?"},
        headers={"X-API-Key": api_key}
    )
    assert response.status_code == 422

@pytest.mark.asyncio
async def test_ask_empty_question(client, api_key):
    response = await client.post(
        "/ask",
        json={"text": "Some text.", "question": ""},
        headers={"X-API-Key": api_key}
    )
    assert response.status_code == 422

@pytest.mark.asyncio
async def test_models_success(client, api_key):
    from app.models import ModelInfo
    with patch("app.main.get_models", new=AsyncMock(return_value=[
        ModelInfo(id="openai/gpt-4o-mini", name="openai/gpt-4o-mini")
    ])):
        response = await client.get("/models", headers={"X-API-Key": api_key})
        assert response.status_code == 200