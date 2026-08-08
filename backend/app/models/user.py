
"""
models/user.py — User Database Model
═════════════════════════════════════

PURPOSE
-------
Defines the `users` table in PostgreSQL via SQLAlchemy ORM.

TABLE: users
------------
    id              UUID, primary key
    email           unique, used for login
    hashed_password bcrypt hash — plain text is NEVER stored
    full_name       display name shown in GCS
    role            enum: ADMIN | OPERATOR | VIEWER
    is_active       bool — soft disable accounts without deleting
    created_at      timestamp
    updated_at      timestamp

RELATIONSHIPS
-------------
    User → AuditLog   (one user → many audit log entries)
    User → Mission    (one user → many missions they created)

ROLES EXPLAINED
---------------
    ADMIN    — Full access: create/delete vehicles, manage users
    OPERATOR — Operational access: create missions, acknowledge alerts
    VIEWER   — Read-only: can see everything but change nothing
"""

# Implementation goes here in Phase 2 (Authentication)

