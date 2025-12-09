from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ml.predictor import get_predictor
from utils.validators import validate_gender, validate_goal, validate_bmi_category
from utils.logger import get_logger

router = APIRouter(prefix="/exercise", tags=["exercise"])
logger = get_logger("exercise_router")

class ExerciseReq(BaseModel):
    gender: str
    goal: str
    bmi_category: str

class ExerciseResp(BaseModel):
    exercise_plan: str

@router.post("/", response_model=ExerciseResp)
def predict_exercise(payload: ExerciseReq):
    logger.info(f"Exercise request: {payload.dict()}")
    validate_gender(payload.gender)
    validate_goal(payload.goal)
    validate_bmi_category(payload.bmi_category)
    predictor = get_predictor()
    try:
        pred = predictor.predict_exercise(payload.gender, payload.goal, payload.bmi_category)
        return {"exercise_plan": str(pred)}
    except Exception:
        logger.exception("Exercise prediction failed")
        raise HTTPException(status_code=500, detail="Exercise prediction failed")
