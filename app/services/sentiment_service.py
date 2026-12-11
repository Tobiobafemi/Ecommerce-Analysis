import re
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyser = SentimentIntensityAnalyzer()

FEATURES = {
    "Material": ["material", "fabric", "texture"],
    "Sizing": ["size", "sizing", "fit", "fits"],
    "Comfort": ["comfort", "comfortable", "uncomfortable"],
    "Quality": ["quality", "durability", "stitching"],
    "Price": ["price", "expensive", "affordable", "overpriced"],
    "Appearance": ["colour", "color", "style", "design", "looks"]
}


def classify_sentiment(score):

    if score >= 0.05:
        return "Positive"

    elif score <= -0.05:
        return "Negative"

    return "Neutral"


def analyse_features(review_text):

    results = {}

    clauses = re.split(
        r"[.!?;]+|\bbut\b|\bhowever\b|\balthough\b",
        review_text,
        flags=re.IGNORECASE
    )

    for feature, keywords in FEATURES.items():

        scores = []

        for clause in clauses:

            words = set(re.findall(r"\b\w+\b", clause.lower()))

            if words.intersection(keywords):

                sentiment = analyser.polarity_scores(clause)
                scores.append(sentiment["compound"])

        if scores:

            average_score = sum(scores) / len(scores)

            results[feature] = {
                "sentiment": classify_sentiment(average_score),
                "score": round(average_score, 4)
            }

        else:

            results[feature] = {
                "sentiment": "Not mentioned",
                "score": None
            }

    return results