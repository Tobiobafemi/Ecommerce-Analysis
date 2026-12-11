from fastapi import APIRouter, Request, HTTPException

from fastapi import APIRouter, Request, HTTPException

from app.services.sentiment_service import analyse_features

from app.schemas import PredictionRequest, PredictionResponse
from app.services.model_service import predict_recommendation

router = APIRouter()


@router.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest, http_request: Request):

    if not http_request.session.get("authenticated"):
        raise HTTPException(
            status_code=401,
            detail="Authentication required"
        )

    result = predict_recommendation(
        request.title,
        request.review_text
    )

    result["feature_sentiment"] = analyse_features(
        request.review_text
    )

    return result