from fastapi import APIRouter
from pydantic import BaseModel
from utils.logger import get_logger

router = APIRouter(prefix="/advice", tags=["advice"])
logger = get_logger("advice_router")

class AdviceReq(BaseModel):
    topic: str

class AdviceResp(BaseModel):
    explanation: str

@router.post("/", response_model=AdviceResp)
def advice(payload: AdviceReq):
    logger.info(f"Advice request: {payload.dict()}")
    # Placeholder — replace with LLM API calls later.
    explanation = f"Placeholder advice on {payload.topic}. Replace this with OpenAI/HF call."
    return {"explanation": explanation}
