from app.database import get_connection


def get_review_summary():
    connection = get_connection()

    try:
        row = connection.execute("""
            SELECT
                COUNT(*) AS total_reviews,
                SUM(CASE WHEN prediction = 1 THEN 1 ELSE 0 END)
                    AS recommended,
                SUM(CASE WHEN prediction = 0 THEN 1 ELSE 0 END)
                    AS not_recommended
            FROM reviews
        """).fetchone()

        total = row["total_reviews"]
        recommended = row["recommended"] or 0
        not_recommended = row["not_recommended"] or 0

        return {
            "total_reviews": total,
            "recommended": recommended,
            "not_recommended": not_recommended,
            "recommendation_rate": round(
                recommended / total * 100, 2
            ) if total > 0 else 0
        }

    finally:
        connection.close()


def get_feature_summary():
    connection = get_connection()

    try:
        rows = connection.execute("""
            SELECT
                feature,
                SUM(CASE WHEN sentiment = 'Positive'
                    THEN 1 ELSE 0 END) AS positive,
                SUM(CASE WHEN sentiment = 'Negative'
                    THEN 1 ELSE 0 END) AS negative,
                SUM(CASE WHEN sentiment = 'Neutral'
                    THEN 1 ELSE 0 END) AS neutral,
                COUNT(score) AS total_mentions,
                ROUND(AVG(score), 4) AS average_score
            FROM feature_sentiments
            GROUP BY feature
            ORDER BY feature
        """).fetchall()

        return [dict(row) for row in rows]

    finally:
        connection.close()