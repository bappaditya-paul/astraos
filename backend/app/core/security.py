
"""
core/security.py — JWT + Password Hashing
══════════════════════════════════════════

PURPOSE
-------
Handles everything related to authentication security:
  - Hashing passwords with bcrypt before storing in DB
  - Verifying passwords at login
  - Creating JWT access tokens
  - Decoding and validating JWT tokens

FUNCTIONS (to be implemented)
------------------------------
    hash_password(plain: str) -> str
        Returns a bcrypt hash of the plain-text password.

    verify_password(plain: str, hashed: str) -> bool
        Returns True if plain matches the stored hash.

    create_access_token(data: dict) -> str
        Creates a signed JWT token that expires in ACCESS_TOKEN_EXPIRE_MINUTES.

    decode_token(token: str) -> dict
        Decodes a JWT token. Raises HTTPException 401 if invalid or expired.
"""

# Implementation goes here in Phase 2 (Authentication)

