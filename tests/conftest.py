import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app

@pytest.fixture
def api_key():
    return "test-secret-key"

@pytest.fixture
async def client(api_key, monkeypatch):
    monkeypatch.setenv("AGENT_API_KEY", api_key)
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as c:
        yield c