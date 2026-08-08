"""
repositories/telemetry_repository.py — Telemetry History DB Access
════════════════════════════════════════════════════════════════════

PURPOSE
-------
The only place in the codebase that reads/writes the
telemetry_records table.

FUNCTIONS (to be implemented)
------------------------------
    insert(db, record: TelemetryRecord) -> None
        INSERT INTO telemetry_records (...)
        Called by TelemetryService every N seconds per vehicle.
        Should be fast — no complex logic here.

    get_history(
        db,
        vehicle_id: UUID,
        start: datetime,
        end: datetime,
        limit: int = 1000
    ) -> list[TelemetryRecord]
        SELECT * FROM telemetry_records
        WHERE vehicle_id = :vehicle_id
          AND recorded_at BETWEEN :start AND :end
        ORDER BY recorded_at ASC
        LIMIT :limit

        Used by the API to serve path data and graphs to the frontend.

    get_latest(db, vehicle_id: UUID) -> TelemetryRecord | None
        SELECT * FROM telemetry_records
        WHERE vehicle_id = :vehicle_id
        ORDER BY recorded_at DESC
        LIMIT 1

        Used to restore simulator state after a restart.

    get_mission_telemetry(db, mission_id: UUID) -> list[TelemetryRecord]
        Joins telemetry_records with missions on vehicle_id + time range
        (mission.started_at → mission.completed_at).
        Used for mission replay feature.

PERFORMANCE NOTE
----------------
Always filter by vehicle_id first, then by time range.
Ensure a composite index exists: (vehicle_id, recorded_at DESC).
"""

# Implementation goes here in Phase 7 (Real-time)
