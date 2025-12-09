from fastapi import HTTPException

GENDERS = {"male", "female", "other", "Male", "Female", "Other"}
GOALS = {"lose_weight", "gain_muscle", "muscle_gain", "maintain_weight", "improve_fitness",
         "Lose weight", "Gain muscle", "maintain_weight", "improve_fitness", "weight_loss"}
BMI_CATEGORIES = {"underweight", "normal", "overweight", "obese",
                  "Underweight", "Normal weight", "Normal", "Overweight", "Obese"}

def validate_gender(gender: str):
    if gender not in GENDERS:
        raise HTTPException(status_code=422, detail=f"Invalid gender: {gender}. Allowed examples: male/female/other")

def validate_goal(goal: str):
    if goal not in GOALS:
        raise HTTPException(status_code=422, detail=f"Invalid goal: {goal}. Allowed examples: lose_weight, muscle_gain")

def validate_bmi_category(cat: str):
    if cat not in BMI_CATEGORIES:
        raise HTTPException(status_code=422, detail=f"Invalid bmi_category: {cat}. Allowed examples: Normal weight, Underweight, Overweight, Obese")
