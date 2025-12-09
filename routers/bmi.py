from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from utils.logger import get_logger

router = APIRouter(prefix="/bmi", tags=["bmi"])
logger = get_logger("bmi_router")

class BMIRequest(BaseModel):
    height_cm: float = Field(..., gt=0)
    weight_kg: float = Field(..., gt=0)
    age: int = Field(..., ge=5, le=120)
    gender: str

class BMIResponse(BaseModel):
    bmi: float
    category: str
    interpretation: str

def categorize_bmi(bmi: float) -> str:
    if bmi < 18.5:
        return "underweight"
    if bmi < 25:
        return "normal"
    if bmi < 30:
        return "overweight"
    return "obese"

def interpretation_for(category: str) -> str:
    return {
        "underweight": "Consider nutritious calorie-dense meals and resistance training.",
        "normal": "Maintain balanced diet and regular exercise.",
        "overweight": "Aim for mild calorie deficit and increased cardio plus resistance training.",
        "obese": "Consult a healthcare provider; aim for gradual weight loss."
    }.get(category, "")

@router.post("/", response_model=BMIResponse)
def calculate_bmi(payload: BMIRequest):
    logger.info(f"Calculating BMI {payload.dict()}")
    try:
        h_m = payload.height_cm / 100.0
        bmi = payload.weight_kg / (h_m*h_m)
        cat = categorize_bmi(bmi)
        interp = interpretation_for(cat)
        return {"bmi": round(bmi,2), "category": cat, "interpretation": interp}
    except Exception:
        logger.exception("BMI calculation failed")
        raise HTTPException(status_code=500, detail="BMI calculation failed")
