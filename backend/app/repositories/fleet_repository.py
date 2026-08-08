
"""
repositories/fleet_repository.py — Fleet Database Access
═════════════════════════════════════════════════════════

FUNCTIONS (to be implemented)
------------------------------
    get_all(db) -> list[Fleet]
        Returns all fleets with their vehicles eager-loaded.

    get_by_id(db, fleet_id) -> Fleet | None

    create(db, fleet: Fleet) -> Fleet

    add_vehicle(db, fleet_id, vehicle_id) -> None
        INSERT INTO fleet_vehicles (fleet_id, vehicle_id) VALUES (...)

    remove_vehicle(db, fleet_id, vehicle_id) -> None
        DELETE FROM fleet_vehicles WHERE fleet_id = ... AND vehicle_id = ...

    delete(db, fleet: Fleet) -> None
        Also cascades to delete fleet_vehicles join records.
"""

# Implementation goes here in Phase 5 (Fleet Management)

