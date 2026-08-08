
"""
database/session.py — SQLAlchemy Async Session Factory
════════════════════════════════════════════════════════

PURPOSE
-------
Creates the async database engine and session factory that the
entire backend uses to communicate with PostgreSQL.

EXPORTS
-------
    engine
        The SQLAlchemy AsyncEngine connected to PostgreSQL.
        Created once at application startup using DATABASE_URL from settings.

    AsyncSessionLocal
        A session factory. Call it to get a new async DB session.
        Used inside the get_db() dependency in core/dependencies.py.

USAGE PATTERN
-------------
    # You never call this directly in route handlers.
    # Use get_db() from core/dependencies.py instead.

    async with AsyncSessionLocal() as session:
        result = await session.execute(select(Vehicle))
"""

# Implementation goes here in Phase 1 (Foundation)

