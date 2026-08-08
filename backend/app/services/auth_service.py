
"""
services/auth_service.py — Authentication Business Logic
═════════════════════════════════════════════════════════

FUNCTIONS (to be implemented)
------------------------------
    login(db, email, password) -> TokenResponse
        1. Looks up user by email — raises 401 if not found
        2. Verifies password against stored hash — raises 401 if wrong
        3. Checks user is_active — raises 403 if disabled
        4. Creates and returns a JWT access token
        5. Writes audit log: "LOGIN"

    get_current_user_info(current_user) -> UserResponse
        Returns the current user's profile (no password field).
"""

# Implementation goes here in Phase 2 (Authentication)

