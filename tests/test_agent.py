import pytest
from unittest.mock import AsyncMock, patch, MagicMock
from app.agent import build_messages, ask

def test_build_messages_no_history():
    msgs = build_messages("Some text.", "What is it?")
    assert msgs[0]["role"] == "system"
    assert "Some text." in msgs[0]["content"]
    assert msgs[1]["role"] == "user"
    assert msgs[1]["content"] == "What is it?"

def test_build_messages_with_history():
    from app.models import Message
    history = [
        Message(role="user", content="Previous question"),
        Message(role="assistant", content="Previous answer"),
    ]
    msgs = build_messages("Some text.", "New question", history)
    assert msgs[1]["role"] == "user"
    assert msgs[1]["content"] == "Previous question"
    assert msgs[2]["role"] == "assistant"
    assert msgs[3]["role"] == "user"
    assert msgs[3]["content"] == "New question"

@pytest.mark.asyncio
async def test_ask():
    mock_response = MagicMock()
    mock_response.choices[0].message.content = "Mocked answer"

    with patch("app.agent.client.chat.completions.create", new=AsyncMock(return_value=mock_response)):
        result = await ask("Some text.", "What is it?")
        assert result == "Mocked answer"