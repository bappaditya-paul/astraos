
"""
repositories/vehicle_repository.py — Vehicle Database Access
═════════════════════════════════════════════════════════════

PURPOSE
-------
The ONLY place in the codebase that writes raw SQLAlchemy queries
for the vehicles table. No business logic here — just DB operations.

THINK OF IT AS: "How do we read and write vehicles in PostgreSQL?"

FUNCTIONS (to be implemented)
------------------------------
    get_all(db) -> list[Vehicle]
        SELECT * FROM vehicles ORDER BY created_at DESC

    get_by_id(db, vehicle_id: UUID) -> Vehicle | None
        SELECT * FROM vehicles WHERE id = :vehicle_id

    get_by_name(db, name: str) -> Vehicle | None
        SELECT * FROM vehicles WHERE name = :name

    create(db, vehicle: Vehicle) -> Vehicle
        INSERT INTO vehicles (...) VALUES (...)

    update(db, vehicle: Vehicle) -> Vehicle
        Commits changes to an already-modified Vehicle object.

    delete(db, vehicle: Vehicle) -> None
        DELETE FROM vehicles WHERE id = :id

    update_telemetry(db, vehicle_id, lat, lon, alt, battery) -> None
        Updates only GPS + battery fields.
        Called rapidly by the simulator — designed to be fast.

WHY SEPARATE FROM SERVICE?
--------------------------
Services can be tested with a mock repository.
If you switch from PostgreSQL to a different DB later,
you only change the repository, not the service or API.
"""

# Implementation goes here in Phase 3 (Vehicle Management)

