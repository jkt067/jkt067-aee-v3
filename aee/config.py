"""Settings, read from environment variables.

Secrets (API keys, passwords) live in Railway's variables, never in this repo.
"""
import os


def _database_url() -> str:
    url = os.environ.get("DATABASE_URL", "sqlite:///aee_dev.db")
    # Railway gives "postgresql://..." (or the older "postgres://"). Name the
    # psycopg2 driver explicitly, since newer SQLAlchemy defaults to a different one.
    for prefix in ("postgres://", "postgresql://"):
        if url.startswith(prefix):
            url = "postgresql+psycopg2://" + url[len(prefix):]
    return url


class Config:
    SECRET_KEY = os.environ.get("SESSION_SECRET", "dev-only-not-secret")
    SQLALCHEMY_DATABASE_URI = _database_url()
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True}  # drop dead DB connections instead of erroring

    GOOGLE_CLIENT_ID = os.environ.get("GOOGLE_CLIENT_ID")
    GOOGLE_CLIENT_SECRET = os.environ.get("GOOGLE_CLIENT_SECRET")
    # The exact callback URL registered in Google Cloud Console.
    GOOGLE_REDIRECT_URI = os.environ.get("GOOGLE_REDIRECT_URI")

    ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY")

    MAX_CONTENT_LENGTH = 10 * 1024 * 1024  # 10 MB upload limit

    # Cookies only over HTTPS when deployed.
    SESSION_COOKIE_SECURE = os.environ.get("RAILWAY_ENVIRONMENT") is not None
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_HTTPONLY = True
    # The "remember me" cookie must follow the same rules, or another website could
    # make a signed-in student's browser submit forms here (cross-site request forgery).
    REMEMBER_COOKIE_SAMESITE = "Lax"
    REMEMBER_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_SECURE = os.environ.get("RAILWAY_ENVIRONMENT") is not None

    # Most AI calls one student can make per day. Keeps a free app affordable and
    # stops one runaway script from spending the whole budget.
    AI_DAILY_LIMIT = int(os.environ.get("AI_DAILY_LIMIT", "300"))


class TestConfig(Config):
    TESTING = True
    REMEMBER_COOKIE_SECURE = False
    SECRET_KEY = "test"
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    SESSION_COOKIE_SECURE = False
