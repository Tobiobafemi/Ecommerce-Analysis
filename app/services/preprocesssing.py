import pandas as pd 

def extract_features(cleaned_review: str) -> pd.DataFrame:

    words = cleaned_review.split()

    review_length = len(cleaned_review)

    word_count = len(words)

    average_Word_length = (
        sum(len(word) for word in words) / word_count
        if word_count > 0 else 0
    )


    return pd.DataFrame({
        "Cleaned Review": [cleaned_review],
        "Review Length": [review_length],
        "Word Count": [word_count],
        "Average Word Length": [average_Word_length]
    })