import logging
from typing import Dict

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI App
app = FastAPI(
    title="Model Serving API",
    description="API for serving ML predictions",
    version="1.0.0",
)

class PredictionRequest(BaseModel):
    feature_value: float

class PredictionResponse(BaseModel):
    prediction: float
    model_version: str

@app.get("/health")
def health_check() -> Dict[str, str]:
    """
    Health check endpoint for Docker/Kubernetes probes.
    """
    return {"status": "healthy"}


@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest) -> PredictionResponse:
    """
    Dummy prediction endpoint. In a real scenario, this would load 
    a model from MLflow model registry and generate a prediction.
    """
    logger.info(f"Received prediction request: {request}")
    try:
        # Dummy prediction logic (y = 2.5 * x)
        pred_value = 2.5 * request.feature_value
        return PredictionResponse(prediction=pred_value, model_version="v1.0")
    except Exception as e:
        logger.error(f"Prediction failed: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error during prediction")
