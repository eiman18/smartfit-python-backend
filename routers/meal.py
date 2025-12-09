from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ml.predictor import get_predictor
from utils.validators import validate_gender, validate_goal, validate_bmi_category
from utils.logger import get_logger

router = APIRouter(prefix="/meal", tags=["meal"])
logger = get_logger("meal_router")

class MealReq(BaseModel):
    gender: str
    goal: str
    bmi_category: str

class MealResp(BaseModel):
    meal_plan: str

@router.post("/", response_model=MealResp)
def predict_meal(payload: MealReq):
    logger.info(f"Meal request: {payload.dict()}")
    validate_gender(payload.gender)
    validate_goal(payload.goal)
    validate_bmi_category(payload.bmi_category)
    predictor = get_predictor()
    try:
        pred = predictor.predict_meal(payload.gender, payload.goal, payload.bmi_category)
        return {"meal_plan": str(pred)}
    except Exception:
        logger.exception("Meal prediction failed")
        raise HTTPException(status_code=500, detail="Meal prediction failed")
