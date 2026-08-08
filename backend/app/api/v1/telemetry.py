"""
api/v1/telemetry.py — Telemetry History REST Endpoints
════════════════════════════════════════════════════════

PURPOSE
-------
HTTP endpoints for querying HISTORICAL telemetry data.

Note: LIVE telemetry is delivered via WebSocket (/ws/telemetry).
These REST endpoints are for graph rendering, path display,
and mission replay — not for real-time updates.

─────────────────────────────────────────────
ROUTES (to be implemented)
─────────────────────────────────────────────

    GET /api/v1/telemetry/{vehicle_id}/history
        Query Parameters:
            start   — ISO8601 datetime (required)
            end     — ISO8601 datetime (required)
            limit   — max records returned (default 1000, max 5000)

        Returns: list of telemetry snapshots ordered by recorded_at ASC.

        Used by frontend to render:
            - Vehicle path on map (list of lat/lon points)
            - Battery graph over time
            - Altitude graph over time
            - Speed graph over time

        Example response:
            [
                {
                    "recorded_at": "2025-01-01T10:00:00Z",
                    "latitude": 23.8300,
                    "longitude": 91.2800,
                    "altitude": 100.0,
                    "speed": 12.5,
                    "heading": 45.0,
                    "battery": 90.0
                },
                ...
            ]

    GET /api/v1/telemetry/{vehicle_id}/latest
        Returns the single most recent telemetry record.
        Useful for initial page load before WebSocket connects.

    GET /api/v1/telemetry/missions/{mission_id}/replay
        Returns all telemetry for a mission's duration.
        Used for mission replay UI feature.
        Raises 404 if mission not found.
        Raises 400 if mission never started (no start/end timestamps).
"""

# Implementation goes here in Phase 7 (Real-time)
