from fastapi import APIRouter

from app.schemas import PredictionRequest, PredictionResponse
from app.services.model_service import predict_recommendation

router = APIRouter()

@router.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):

    result = predict_recommendation(

        request.title,
        request.review_text

    )

    return result