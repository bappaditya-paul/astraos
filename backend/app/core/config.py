
"""
core/config.py — Application Configuration
════════════════════════════════════════════

PURPOSE
-------
Centralises ALL environment-variable-driven configuration.
Uses pydantic-settings so every value is type-validated at startup.

HOW IT WORKS
------------
Reads from the .env file (or real environment variables in production).

USAGE (everywhere in the app)
------------------------------
    from app.core.config import settings

    settings.DATABASE_URL      # "postgresql+asyncpg://..."
    settings.SECRET_KEY        # JWT signing key
    settings.CORS_ORIGINS      # ["http://localhost:5173"]
"""

# Implementation goes here in Phase 1

