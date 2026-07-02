# Mini LLM Agent

A lightweight LLM agent built with FastAPI and OpenRouter. It accepts a text and a question, and returns an answer based strictly on the provided text.

## Features

- Answer questions grounded strictly in provided text
- Multi-turn conversation history
- Streaming responses
- Model selection
- API key authentication
- Rate limiting
- Docker support

## Requirements

- Python 3.11+
- OpenRouter API key
- Docker (optional)

## Setup

1. Clone the repo and install dependencies:

        pip install -r requirements.txt

2. Create a `.env` file:

        OPENROUTER_API_KEY=your_openrouter_key
        AGENT_API_KEY=your_secret_key

3. Run the server:

        uvicorn app.main:app --reload

## Docker

    docker-compose up --build

## Endpoints

| Method | Endpoint      | Description        |
|--------|---------------|--------------------|
| POST   | /ask          | Get a full answer  |
| POST   | /ask/stream   | Stream the answer  |
| GET    | /models       | List available models |

## Authentication

All endpoints require an X-API-Key header:

    X-API-Key: your_secret_key

## Example Request

    POST /ask
    X-API-Key: your_secret_key

    {
      "text": "The Eiffel Tower was built in 1889 in Paris.",
      "question": "Where was the Eiffel Tower built?"
    }

## Example Response

    {
      "answer": "The Eiffel Tower was built in Paris.",
      "request_id": "3db99814-9cc9-431b-96ba-73f53d6054de"
    }

## Tests

    python -m pytest tests/ -v