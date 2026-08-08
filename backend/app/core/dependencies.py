
"""
core/dependencies.py — FastAPI Shared Dependencies
════════════════════════════════════════════════════

PURPOSE
-------
Defines reusable FastAPI dependency functions that are injected
into route handlers using `Depends(...)`.

DEPENDENCIES (to be implemented)
---------------------------------
    get_db() -> AsyncSession
        Yields an async SQLAlchemy database session.
        Automatically commits or rolls back on completion.
        Used in every route that touches the database.

        Example:
            @router.get("/vehicles")
            async def list_vehicles(db: AsyncSession = Depends(get_db)):
                ...

    get_current_user(token: str) -> User
        Reads the JWT from the Authorization header,
        validates it, and returns the current User object.
        Raises 401 if token is missing or invalid.

    require_admin(user: User = Depends(get_current_user)) -> User
        Raises 403 if the current user is not an ADMIN.

    require_operator(user: User = Depends(get_current_user)) -> User
        Raises 403 if the current user is VIEWER (read-only).
"""

# Implementation goes here in Phase 2 (Authentication)

