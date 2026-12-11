import os
import secrets


def authenticate_user(username: str, password: str) -> bool:

    expected_username = os.environ["ADMIN_USERNAME"]
    expected_password = os.environ["ADMIN_PASSWORD"]

    username_correct = secrets.compare_digest(
        username.encode(), expected_username.encode()
    )

    password_correct = secrets.compare_digest(
        password.encode(), expected_password.encode()
    )

    return username_correct and password_correct