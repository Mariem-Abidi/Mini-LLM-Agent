import os
from typing import AsyncGenerator, List, Optional
from openai import AsyncOpenAI
from dotenv import load_dotenv
from app.models import Message, ModelInfo

load_dotenv()

client = AsyncOpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

def build_messages(text: str, question: str, history: Optional[List[Message]] = None) -> list:
    messages = [
        {
            "role": "system",
            "content": f"""You are a helpful assistant. Answer the question based strictly on the provided text.
If the answer is not in the text, say "I don't know".

Text:
{text}"""
        }
    ]

    if history:
        for msg in history:
            messages.append({"role": msg.role, "content": msg.content})

    messages.append({"role": "user", "content": question})

    return messages

async def ask(
    text: str,
    question: str,
    model: str = "openai/gpt-4o-mini",
    history: Optional[List[Message]] = None
) -> str:
    messages = build_messages(text, question, history)

    response = await client.chat.completions.create(
        model=model,
        messages=messages,
    )

    return response.choices[0].message.content

async def ask_stream(
    text: str,
    question: str,
    model: str = "openai/gpt-4o-mini",
    history: Optional[List[Message]] = None
) -> AsyncGenerator[str, None]:
    messages = build_messages(text, question, history)

    stream = await client.chat.completions.create(
        model=model,
        messages=messages,
        stream=True,
    )

    async for chunk in stream:
        delta = chunk.choices[0].delta.content
        if delta:
            yield delta

async def get_models() -> list[ModelInfo]:
    response = await client.models.list()
    return [
        ModelInfo(id=m.id, name=m.id)
        for m in response.data
    ]