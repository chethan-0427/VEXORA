import os
from dotenv import load_dotenv
from datetime import timedelta

load_dotenv()


def get_required_env(name):
    value = os.getenv(name)
    if not value:
        raise ValueError(f"{name} must be configured.")
    return value


def get_cashfree_env():
    environment = os.getenv("CASHFREE_ENV", "sandbox").lower()

    if environment not in ("sandbox", "production"):
        raise ValueError("CASHFREE_ENV must be sandbox or production.")

    return environment


class Config:
    SECRET_KEY = get_required_env("SECRET_KEY")
    JWT_SECRET_KEY = get_required_env("JWT_SECRET_KEY")

    raw_db_url = os.getenv("DATABASE_URL", "sqlite:///vexora.db")

    if raw_db_url.startswith("postgres://"):
        raw_db_url = raw_db_url.replace("postgres://", "postgresql://", 1)

    if raw_db_url.startswith("postgresql://"):
        raw_db_url = raw_db_url.replace(
            "postgresql://", "postgresql+psycopg2://", 1
        )

    SQLALCHEMY_DATABASE_URI = raw_db_url
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=2)

    CASHFREE_CLIENT_ID = os.getenv("CASHFREE_CLIENT_ID")
    CASHFREE_CLIENT_SECRET = os.getenv("CASHFREE_CLIENT_SECRET")

    CASHFREE_ENV = get_cashfree_env()
    CASHFREE_API_VERSION = "2025-01-01"

    CASHFREE_BASE_URL = (
        "https://sandbox.cashfree.com/pg"
        if CASHFREE_ENV == "sandbox"
        else "https://api.cashfree.com/pg"
    )
