from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ml.predictor import get_predictor
from utils.validators import validate_gender, validate_goal, validate_bmi_category
from utils.logger import get_logger

router = APIRouter(prefix="/recommend", tags=["recommend"])
logger = get_logger("recommend_router")

class RecommendReq(BaseModel):
    gender: str
    goal: str
    bmi_category: str

class RecommendResp(BaseModel):
    exercise_plan: str
    meal_plan: str

@router.post("/", response_model=RecommendResp)
def recommend(payload: RecommendReq):
    logger.info(f"Recommend request: {payload.dict()}")
    validate_gender(payload.gender)
    validate_goal(payload.goal)
    validate_bmi_category(payload.bmi_category)
    predictor = get_predictor()
    try:
        exercise = predictor.predict_exercise(payload.gender, payload.goal, payload.bmi_category)
        meal = predictor.predict_meal(payload.gender, payload.goal, payload.bmi_category)
        return {"exercise_plan": str(exercise), "meal_plan": str(meal)}
    except Exception:
        logger.exception("Recommendation failed")
        raise HTTPException(status_code=500, detail="Recommendation failed")
