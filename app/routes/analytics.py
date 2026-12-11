from fastapi import APIRouter, Request, HTTPException

from app.services.analytics_service import (
    get_review_summary,
    get_feature_summary
)

router = APIRouter(prefix="/analytics")


@router.get("/summary")
def review_summary(request: Request):
    if not request.session.get("authenticated"):
        raise HTTPException(
            status_code=401,
            detail="Authentication required"
        )

    return get_review_summary()


@router.get("/features")
def feature_summary(request: Request):
    if not request.session.get("authenticated"):
        raise HTTPException(
            status_code=401,
            detail="Authentication required"
        )

    return get_feature_summary()