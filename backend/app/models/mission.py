"""
models/mission.py — Mission & Waypoint Database Models
═══════════════════════════════════════════════════════

PURPOSE
-------
Defines the `missions` and `mission_waypoints` tables.

─────────────────────────────────────────────
TABLE: missions
─────────────────────────────────────────────
    id              UUID, primary key
    name            e.g. "Survey Grid Alpha"
    description     optional free-text
    status          enum: PLANNED | IN_PROGRESS | COMPLETED | ABORTED | FAILED
    vehicle_id      FK → vehicles.id  (which vehicle executes this)
    created_by      FK → users.id     (which operator created it)

    # Execution tracking
    current_waypoint_sequence  int (nullable)
        Index of the waypoint the vehicle is currently flying to.
        Null when status is PLANNED (not started yet).
        Example: 3 means the vehicle is heading toward waypoint #3.

    progress_percent  float (nullable)
        Overall mission progress as 0.0–100.0.
        Calculated as: (completed_waypoints / total_waypoints) × 100
        Null when status is PLANNED.

    started_at      timestamp (nullable)
        Set when status transitions PLANNED → IN_PROGRESS.
        Used to query telemetry history for mission replay.

    completed_at    timestamp (nullable)
        Set when status transitions → COMPLETED | ABORTED | FAILED.
        Duration = completed_at - started_at.

    created_at      timestamp
    updated_at      timestamp

─────────────────────────────────────────────
TABLE: mission_waypoints
─────────────────────────────────────────────
    id              UUID, primary key
    mission_id      FK → missions.id
    sequence        int — order of the waypoint (1, 2, 3, ...)
    latitude        float
    longitude       float
    altitude        float — target altitude at this waypoint

    reached_at      timestamp (nullable)
        Set by the telemetry service when the vehicle arrives within
        WAYPOINT_RADIUS_METRES of this waypoint's coordinates.

─────────────────────────────────────────────
GCS DISPLAY ENABLED BY THESE FIELDS
─────────────────────────────────────────────

With progress tracking, the dashboard can show:

    MISSION: Survey Alpha
    ─────────────────────────────────────
    Progress:  ███████░░░  72%

    Current waypoint:  7 of 10
    Vehicle:           Drone-01
    Battery:           64%

    Started:   2025-01-01 10:00:00
    Elapsed:   00:14:32

    Waypoints:
        ✅ 1 → reached 10:01:02
        ✅ 2 → reached 10:03:44
        🚁 7 → in progress
        ⬜ 8, 9, 10

─────────────────────────────────────────────
WAYPOINT DETECTION LOGIC
─────────────────────────────────────────────
The TelemetryService checks each incoming position update:

    for each active mission:
        next_wp = get_next_waypoint(mission)
        if haversine_distance(vehicle_pos, next_wp) < WAYPOINT_RADIUS:
            mark waypoint as reached (reached_at = now)
            advance current_waypoint_sequence
            recalculate progress_percent
            if last waypoint reached → set status = COMPLETED

RELATIONSHIPS
-------------
    Mission → Vehicle            (assigned to one vehicle)
    Mission → User               (created by one user)
    Mission → MissionWaypoints   (ordered waypoints list)
    Mission ← TelemetryRecords   (via started_at / completed_at time range)
"""

# Implementation goes here in Phase 4 (Mission Planning)
