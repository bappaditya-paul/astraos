
"""
repositories/mission_repository.py — Mission Database Access
══════════════════════════════════════════════════════════════

FUNCTIONS (to be implemented)
------------------------------
    get_all(db) -> list[Mission]
        Returns all missions with their waypoints eager-loaded.

    get_by_id(db, mission_id) -> Mission | None
        Returns mission with waypoints. Returns None if not found.

    get_active_by_vehicle(db, vehicle_id) -> Mission | None
        SELECT * FROM missions
        WHERE vehicle_id = :vehicle_id AND status = 'IN_PROGRESS'
        Used to check if a vehicle is already busy.

    create_with_waypoints(db, mission, waypoints) -> Mission
        Atomically creates the mission + all its waypoints in one transaction.
        If waypoint creation fails, the whole thing rolls back.

    update_status(db, mission_id, new_status) -> Mission
        UPDATE missions SET status = :status WHERE id = :mission_id
"""

# Implementation goes here in Phase 4 (Mission Planning)

