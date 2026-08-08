
"""
schemas/auth.py — Authentication Pydantic Schemas
══════════════════════════════════════════════════

SCHEMAS (to be implemented)
----------------------------
    LoginRequest
        Used in: POST /api/v1/auth/login
        Fields:  email (str), password (str)

    TokenResponse
        Returned after successful login.
        Fields:  access_token (str), token_type = "bearer"

    UserResponse
        Used in: GET /api/v1/auth/me
        Returns: id, email, full_name, role, is_active
        NEVER returns hashed_password.
"""

# Implementation goes here in Phase 2 (Authentication)

