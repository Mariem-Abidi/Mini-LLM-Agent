import logging
import uuid
from fastapi import FastAPI, HTTPException, Request, Depends
from fastapi.responses import StreamingResponse
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from app.models import AgentRequest, AgentResponse, ModelsResponse
from app.agent import ask, ask_stream, get_models
from app.auth import verify_api_key

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

limiter = Limiter(key_func=get_remote_address)
app = FastAPI(title="Mini LLM Agent")
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.post("/ask", response_model=AgentResponse)
@limiter.limit("20/minute")
async def ask_endpoint(
    request: Request,
    body: AgentRequest,
    _: str = Depends(verify_api_key)
) -> AgentResponse:
    request_id = str(uuid.uuid4())
    try:
        logger.info(f"[{request_id}] Model: {body.model} | Question: {body.question}")
        answer = await ask(body.text, body.question, body.model, body.history)
        logger.info(f"[{request_id}] Answer: {answer}")
        return AgentResponse(answer=answer, request_id=request_id)
    except Exception as e:
        logger.error(f"[{request_id}] Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/ask/stream")
@limiter.limit("20/minute")
async def ask_stream_endpoint(
    request: Request,
    body: AgentRequest,
    _: str = Depends(verify_api_key)
):
    request_id = str(uuid.uuid4())
    try:
        logger.info(f"[{request_id}] Stream | Model: {body.model} | Question: {body.question}")
        return StreamingResponse(
            ask_stream(body.text, body.question, body.model, body.history),
            media_type="text/plain",
            headers={"X-Request-ID": request_id}
        )
    except Exception as e:
        logger.error(f"[{request_id}] Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/models", response_model=ModelsResponse)
@limiter.limit("10/minute")
async def list_models(
    request: Request,
    _: str = Depends(verify_api_key)
) -> ModelsResponse:
    try:
        models = await get_models()
        return ModelsResponse(models=models)
    except Exception as e:
        logger.error(f"Error fetching models: {e}")
        raise HTTPException(status_code=500, detail=str(e))