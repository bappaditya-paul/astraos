
"""
app/main.py — AstraOS FastAPI Application Entry Point
═══════════════════════════════════════════════════════

PURPOSE
-------
This is the top-level file that creates and configures the FastAPI
application. Everything starts here.

WHAT IT DOES
------------
1. Creates the FastAPI app instance
2. Registers all API routers (vehicles, missions, fleets, auth, etc.)
3. Configures CORS (so the React frontend at localhost:5173 can talk to it)
4. Sets up the WebSocket endpoint
5. On startup: initialises the DB connection pool
6. On shutdown: closes the DB connection pool

HOW TO RUN
----------
    uvicorn app.main:app --reload

ROUTES REGISTERED
-----------------
    /api/v1/auth        → auth.py
    /api/v1/vehicles    → vehicles.py
    /api/v1/missions    → missions.py
    /api/v1/fleets      → fleets.py
    /api/v1/alerts      → alerts.py
    /api/v1/dashboard   → dashboard.py
    /ws/telemetry       → websocket/manager.py
"""

# Implementation goes here in Phase 1

