import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "commerce.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_db():
    connection = get_connection()

    try:
        with connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS reviews (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT,
                    review_text TEXT NOT NULL,
                    prediction INTEGER NOT NULL,
                    recommendation TEXT NOT NULL,
                    source TEXT DEFAULT 'manual',
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)

            connection.execute("""
                CREATE TABLE IF NOT EXISTS feature_sentiments (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    review_id INTEGER NOT NULL,
                    feature TEXT NOT NULL,
                    sentiment TEXT NOT NULL,
                    score REAL,
                    FOREIGN KEY (review_id)
                        REFERENCES reviews(id)
                        ON DELETE CASCADE
                )
            """)
    finally:
        connection.close()


def save_review(title, review_text, result, source="manual"):
    connection = get_connection()

    try:
        with connection:
            cursor = connection.execute("""
                INSERT INTO reviews (
                    title,
                    review_text,
                    prediction,
                    recommendation,
                    source
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                title,
                review_text,
                result["prediction"],
                result["recommendation"],
                source
            ))

            review_id = cursor.lastrowid

            for feature, details in result["feature_sentiment"].items():
                connection.execute("""
                    INSERT INTO feature_sentiments (
                        review_id,
                        feature,
                        sentiment,
                        score
                    )
                    VALUES (?, ?, ?, ?)
                """, (
                    review_id,
                    feature,
                    details["sentiment"],
                    details["score"]
                ))

        return review_id

    finally:
        connection.close()

    