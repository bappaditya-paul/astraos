
"""
database/base.py — SQLAlchemy Declarative Base
════════════════════════════════════════════════

PURPOSE
-------
Defines the shared Base class that ALL SQLAlchemy models inherit from.

WHY THIS EXISTS
---------------
SQLAlchemy needs a single Base class to track all model classes and
their mapped tables. By importing Base here and having all models
extend it, Alembic can auto-detect the full schema for migrations.

USAGE
-----
    # In every model file:
    from app.database.base import Base

    class Vehicle(Base):
        __tablename__ = "vehicles"
        ...

    # In alembic/env.py:
    from app.database.base import Base
    target_metadata = Base.metadata
"""

# Implementation goes here in Phase 1 (Foundation)

