"""
ML Predictor module for loading and using trained models.
Loads exercise and meal recommendation models with encoders.
"""
import os
import joblib
from typing import Dict, Any
from utils.logger import get_logger

logger = get_logger("ml_predictor")

class Predictor:
    """Singleton predictor class for exercise and meal recommendations."""
    
    def __init__(self):
        self.models_dir = os.path.join(os.path.dirname(__file__), "models")
        self.exercise_model = None
        self.meal_model = None
        self.encoders = None
        self._load_models()
    
    def _load_models(self):
        """Load all ML models and encoders from disk."""
        try:
            exercise_path = os.path.join(self.models_dir, "exercise_model.pkl")
            meal_path = os.path.join(self.models_dir, "meal_model.pkl")
            encoders_path = os.path.join(self.models_dir, "encoders.pkl")
            
            logger.info(f"Loading models from {self.models_dir}")
            
            if os.path.exists(exercise_path):
                self.exercise_model = joblib.load(exercise_path)
                logger.info("Exercise model loaded successfully")
            else:
                logger.warning(f"Exercise model not found at {exercise_path}")
            
            if os.path.exists(meal_path):
                self.meal_model = joblib.load(meal_path)
                logger.info("Meal model loaded successfully")
            else:
                logger.warning(f"Meal model not found at {meal_path}")
            
            if os.path.exists(encoders_path):
                self.encoders = joblib.load(encoders_path)
                logger.info("Encoders loaded successfully")
            else:
                logger.warning(f"Encoders not found at {encoders_path}")
                
        except Exception as e:
            logger.exception(f"Error loading models: {e}")
            raise
    
    def _encode_input(self, gender: str, goal: str, bmi_category: str) -> Any:
        """
        Encode input features using loaded encoders.
        Returns encoded feature array ready for model prediction.
        """
        if self.encoders is None:
            raise ValueError("Encoders not loaded")
        
        # Map user inputs to encoder's expected format
        # Gender mapping: male/female/other -> Male/Female
        gender_map = {
            'male': 'Male',
            'female': 'Female',
            'other': 'Male',  # Default to Male for 'other'
            'Male': 'Male',
            'Female': 'Female'
        }
        
        # Goal mapping: various goal formats -> fat_burn/muscle_gain
        goal_map = {
            'lose_weight': 'fat_burn',
            'weight_loss': 'fat_burn',
            'fat_loss': 'fat_burn',
            'gain_muscle': 'muscle_gain',
            'muscle_gain': 'muscle_gain',
            'build_muscle': 'muscle_gain',
            'maintain_weight': 'fat_burn',  # Default to fat_burn
            'improve_fitness': 'fat_burn',  # Default to fat_burn
            'fat_burn': 'fat_burn',
            'Lose weight': 'fat_burn',
            'Gain muscle': 'muscle_gain'
        }
        
        # BMI Category mapping: various formats -> Normal weight/Underweight/Overweight/Obesity
        bmi_map = {
            'underweight': 'Underweight',
            'normal': 'Normal weight',
            'normal weight': 'Normal weight',
            'overweight': 'Overweight',
            'obese': 'Obesity',
            'obesity': 'Obesity',
            'Underweight': 'Underweight',
            'Normal': 'Normal weight',
            'Normal weight': 'Normal weight',
            'Overweight': 'Overweight',
            'Obese': 'Obesity',
            'Obesity': 'Obesity'
        }
        
        # Apply mappings
        gender_encoded = gender_map.get(gender, 'Male')
        goal_encoded = goal_map.get(goal, 'fat_burn')
        bmi_encoded = bmi_map.get(bmi_category, 'Normal weight')
        
        logger.info(f"Mapping: {gender}->{gender_encoded}, {goal}->{goal_encoded}, {bmi_category}->{bmi_encoded}")
        
        # Encode using the LabelEncoders
        try:
            gender_val = self.encoders['Gender'].transform([gender_encoded])[0]
            goal_val = self.encoders['Goal'].transform([goal_encoded])[0]
            bmi_val = self.encoders['BMI_Category'].transform([bmi_encoded])[0]
            
            return [[gender_val, goal_val, bmi_val]]
        except KeyError as e:
            logger.error(f"Encoder key error: {e}")
            raise ValueError(f"Invalid encoder key: {e}")
        except Exception as e:
            logger.error(f"Encoding error: {e}")
            raise
    
    def predict_exercise(self, gender: str, goal: str, bmi_category: str) -> str:
        """
        Predict exercise plan based on user profile.
        
        Args:
            gender: User's gender (male/female/other)
            goal: Fitness goal (lose_weight/gain_muscle/maintain_weight/improve_fitness)
            bmi_category: BMI category (underweight/normal/overweight/obese)
            
        Returns:
            Exercise plan recommendation as string
        """
        if self.exercise_model is None:
            raise ValueError("Exercise model not loaded")
        
        try:
            encoded = self._encode_input(gender, goal, bmi_category)
            prediction = self.exercise_model.predict(encoded)
            logger.info(f"Exercise prediction: {prediction[0]}")
            return str(prediction[0])
        except Exception as e:
            logger.exception(f"Exercise prediction error: {e}")
            raise
    
    def predict_meal(self, gender: str, goal: str, bmi_category: str) -> str:
        """
        Predict meal plan based on user profile.
        
        Args:
            gender: User's gender (male/female/other)
            goal: Fitness goal (lose_weight/gain_muscle/maintain_weight/improve_fitness)
            bmi_category: BMI category (underweight/normal/overweight/obese)
            
        Returns:
            Meal plan recommendation as string
        """
        if self.meal_model is None:
            raise ValueError("Meal model not loaded")
        
        try:
            encoded = self._encode_input(gender, goal, bmi_category)
            prediction = self.meal_model.predict(encoded)
            logger.info(f"Meal prediction: {prediction[0]}")
            return str(prediction[0])
        except Exception as e:
            logger.exception(f"Meal prediction error: {e}")
            raise


# Singleton instance
_predictor_instance = None

def get_predictor() -> Predictor:
    """
    Get or create singleton Predictor instance.
    This ensures models are loaded only once.
    """
    global _predictor_instance
    if _predictor_instance is None:
        _predictor_instance = Predictor()
    return _predictor_instance
