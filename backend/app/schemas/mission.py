
"""
schemas/mission.py — Mission Pydantic Schemas
══════════════════════════════════════════════

PURPOSE
-------
API data contract for missions and their waypoints.

SCHEMAS (to be implemented)
----------------------------
    WaypointCreate
        A single waypoint in a mission.
        Fields: sequence (int), latitude, longitude, altitude

    MissionCreate
        Used in: POST /api/v1/missions
        Fields:  name, description?, vehicle_id, waypoints (list of WaypointCreate)

        Example request body:
            {
                "name": "Survey Grid Alpha",
                "vehicle_id": "drone-uuid",
                "waypoints": [
                    {"sequence": 1, "latitude": 23.83, "longitude": 91.28, "altitude": 100},
                    {"sequence": 2, "latitude": 23.84, "longitude": 91.29, "altitude": 100}
                ]
            }

    MissionUpdate
        Used in: PATCH /api/v1/missions/{id}
        Typically used to update status (e.g. mark as ABORTED).

    WaypointResponse
        Full waypoint data returned in responses.

    MissionResponse
        Full mission data including embedded waypoints list.
"""

# Implementation goes here in Phase 4 (Mission Planning)

