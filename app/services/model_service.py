from pathlib import Path
import joblib

from app.services.preprocesssing import extract_features

BASE_DIR = Path(__file__).resolve().parents[2]

MODELS_DIR = BASE_DIR / "models"

model = joblib.load(
    MODELS_DIR / "recommendation_model.pkl"
)


def predict_recommendation(title: str, review_text: str):

    combined_text = f"{title} {review_text}".strip()

    features = extract_features(combined_text)

    prediction = int(model.predict(features)[0])

    recommendation = (
        "Recommended"
        if prediction == 1
        else "Not Recommended"
    )

    return {
        "prediction": prediction,
        "recommendation": recommendation
    }