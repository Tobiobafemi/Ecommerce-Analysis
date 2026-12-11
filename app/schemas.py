from pydantic import BaseModel, Field, field_validator


class PredictionRequest(BaseModel):

    title: str = Field(
        default="",
        max_length=200
    )

    review_text: str = Field(
        min_length=1,
        max_length=5000
    )

    @field_validator("review_text")
    @classmethod
    def validate_review(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Review cannot be empty")

        if not any(char.isalpha() for char in value):
            raise ValueError("Review must contain letters")

        return value


class FeatureSentiment(BaseModel):
    sentiment: str
    score: float | None


class PredictionResponse(BaseModel):
    prediction: int = Field(ge=0, le=1)
    recommendation: str
    feature_sentiment: dict[str, FeatureSentiment]