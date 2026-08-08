
"""
schemas/fleet.py — Fleet Pydantic Schemas
══════════════════════════════════════════

SCHEMAS (to be implemented)
----------------------------
    FleetCreate
        Used in: POST /api/v1/fleets
        Fields:  name, description?, vehicle_ids (list of UUIDs to initially add)

    FleetUpdate
        Used in: PATCH /api/v1/fleets/{id}
        Fields:  name?, description?, vehicle_ids? (replaces current membership)

    FleetResponse
        Returns: id, name, description, vehicles (list of VehicleResponse)
"""

# Implementation goes here in Phase 5 (Fleet Management)

