"""Application configuration loaded safely from environment variables.

Keeping secrets out of source code ensures credentials (like FLASK_SECRET_KEY
and GEMINI_API_KEY) are never accidentally committed to Git.
"""

import os
import secrets
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


class Config:
    """Base configuration class for the Flask application."""

    # Secret key protects session cookies and CSRF tokens.
    # If FLASK_SECRET_KEY is not set in .env, a temporary random key is used
    # so the app still starts safely for beginners (sessions reset on restart).
    SECRET_KEY = os.getenv("FLASK_SECRET_KEY") or secrets.token_hex(32)

    DEBUG = os.getenv("FLASK_DEBUG", "false").lower() in ("1", "true", "yes")

    # SQLite database path inside instance/ folder (created automatically).
    INSTANCE_DIR = BASE_DIR / "instance"
    DEFAULT_DB_PATH = INSTANCE_DIR / "tax_planner.db"
    DATABASE_PATH = Path(os.getenv("DATABASE_PATH") or DEFAULT_DB_PATH)

    # Folder holding configurable JSON tax-rule files (one file per FY).
    TAX_RULES_DIR = BASE_DIR / "tax_rules"

    # Optional Gemini API configuration (strictly used only for explanations).
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-flash-latest").strip() or "gemini-flash-latest"

    # Session cookie security settings.
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    PERMANENT_SESSION_LIFETIME = 60 * 60 * 24  # 24 hours
