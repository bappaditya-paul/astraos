
"""
tests/test_auth.py — Authentication API Tests
═══════════════════════════════════════════════

TEST CASES (to be implemented)
--------------------------------
    test_login_success
        POST /api/v1/auth/login with correct credentials → 200 OK + token

    test_login_wrong_password
        POST /api/v1/auth/login with bad password → 401 Unauthorized

    test_login_nonexistent_user
        POST /api/v1/auth/login with unknown email → 401 Unauthorized

    test_get_me_with_valid_token
        GET /api/v1/auth/me with Bearer token → 200 OK + user data

    test_get_me_without_token
        GET /api/v1/auth/me without Authorization header → 401 Unauthorized

    test_get_me_with_expired_token
        GET /api/v1/auth/me with expired JWT → 401 Unauthorized
"""

# Tests go here in Phase 2 (Authentication)

