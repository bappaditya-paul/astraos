
"""
services/mission_service.py — Mission Business Logic
═════════════════════════════════════════════════════

PURPOSE
-------
Business logic for creating and managing missions.

FUNCTIONS (to be implemented)
------------------------------
    create_mission(db, data: MissionCreate, current_user) -> Mission
        1. Validates current_user is ADMIN or OPERATOR
        2. Checks vehicle_id exists — raises 404 if not
        3. Checks vehicle status is ONLINE — raises 409 if busy/offline
        4. Creates the Mission record
        5. Creates all MissionWaypoint records in sequence order
        6. Updates vehicle status to MISSION
        7. Writes audit log
        8. Returns the mission with waypoints

    abort_mission(db, mission_id, current_user) -> Mission
        1. Checks mission exists and status is IN_PROGRESS
        2. Sets mission status → ABORTED
        3. Sets assigned vehicle status → ONLINE (freed up)
        4. Creates CRITICAL alert: "Mission aborted by {user}"
        5. Writes audit log

    complete_mission(db, mission_id) -> Mission
        Called internally when simulator reports mission done.
        Sets status → COMPLETED, vehicle → ONLINE.

KEY RULE
--------
A vehicle can only have ONE active mission at a time.
"""

# Implementation goes here in Phase 4 (Mission Planning)

