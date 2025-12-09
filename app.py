import os
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from routers import bmi, exercise, meal, recommend, advice
from utils.logger import get_logger
from dotenv import load_dotenv

load_dotenv()
logger = get_logger("app")

app = FastAPI(title="SmartFit-Backend", version="1.0.0")

# UPDATED CORS - Added 10.0.2.2 for Android emulator
origins = [
    "http://localhost",
    "http://127.0.0.1", 
    "http://10.135.53.73",
    "http://10.0.2.2",  # ADD THIS FOR ANDROID EMULATOR
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# include routers
app.include_router(bmi.router)
app.include_router(exercise.router)
app.include_router(meal.router)
app.include_router(recommend.router)
app.include_router(advice.router)

@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(f"REQUEST START {request.method} {request.url.path} from {request.client.host if request.client else 'unknown'}")
    try:
        response = await call_next(request)
        logger.info(f"REQUEST END {request.method} {request.url.path} -> {response.status_code}")
        return response
    except Exception as e:
        logger.exception("Unhandled exception")
        return JSONResponse(status_code=500, content={"detail": "Internal server error"})

@app.get("/")
def root():
    return {"message": "SmartFit Backend (phase-1) - models loaded from ml/models/"}