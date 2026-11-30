import os
from dotenv import load_dotenv
from datetime import timedelta

load_dotenv()


def get_cashfree_env():
    environment = os.getenv("CASHFREE_ENV", "sandbox").lower()

    if environment not in ("sandbox", "production"):
        raise ValueError("CASHFREE_ENV must be sandbox or production.")

    return environment


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "vexora_production_secret_key_2026")

    raw_db_url = os.getenv("DATABASE_URL", "sqlite:///vexora.db")
    if raw_db_url.startswith("postgres://"):
        raw_db_url = raw_db_url.replace("postgres://", "postgresql://", 1)

    SQLALCHEMY_DATABASE_URI = raw_db_url

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "vexora_jwt_production_secret_2026")
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=2)

    # CASHFREE PAYMENT GATEWAY
    CASHFREE_CLIENT_ID = os.getenv("CASHFREE_CLIENT_ID")
    CASHFREE_CLIENT_SECRET = os.getenv("CASHFREE_CLIENT_SECRET")
    CASHFREE_ENV = get_cashfree_env()

    CASHFREE_API_VERSION = "2025-01-01"

    CASHFREE_BASE_URL = (
        "https://sandbox.cashfree.com/pg"
        if CASHFREE_ENV == "sandbox"
        else "https://api.cashfree.com/pg"
    )

    if not SECRET_KEY or not JWT_SECRET_KEY:
        raise ValueError(
            "SECRET_KEY and JWT_SECRET_KEY must be configured in the .env file."
        )