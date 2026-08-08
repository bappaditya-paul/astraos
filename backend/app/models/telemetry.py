"""
models/telemetry.py — Telemetry History Database Model
═══════════════════════════════════════════════════════

PURPOSE
-------
Stores a time-series log of every telemetry snapshot received
from every vehicle.

The `vehicles` table stores CURRENT state (latest position).
This table stores HISTORICAL state (every position ever received).

─────────────────────────────────────────────
TABLE: telemetry_records
─────────────────────────────────────────────
    id          UUID, primary key
    vehicle_id  FK → vehicles.id
    recorded_at timestamp — when this snapshot was captured

    # Position
    latitude    float
    longitude   float
    altitude    float   — metres above sea level

    # Movement
    speed       float   — ground speed in m/s
    heading     float   — compass heading 0–360°

    # Power
    battery     float   — battery percentage 0.0–100.0

    # Source
    adapter_type  string — which adapter generated this record
                           (SIMULATOR | MAVLINK | ROS2)
                           Useful for filtering simulated vs real data.

─────────────────────────────────────────────
WHAT THIS ENABLES
─────────────────────────────────────────────
With this table you can build:

    Vehicle path on map
        SELECT latitude, longitude FROM telemetry_records
        WHERE vehicle_id = :id ORDER BY recorded_at

    Battery graph over time
        SELECT battery, recorded_at FROM telemetry_records
        WHERE vehicle_id = :id AND recorded_at > :start

    Altitude graph over flight
        SELECT altitude, recorded_at FROM telemetry_records
        WHERE vehicle_id = :id AND recorded_at BETWEEN :start AND :end

    Mission replay
        SELECT * FROM telemetry_records
        WHERE vehicle_id = :id
        AND recorded_at BETWEEN mission.started_at AND mission.completed_at

─────────────────────────────────────────────
WRITE FREQUENCY
─────────────────────────────────────────────
A record is written every telemetry tick (default every 2 seconds).
For 10 vehicles over 8 hours of operation:
    10 vehicles × (3600 × 8 / 2) ticks = 144,000 rows/day

PostgreSQL handles this easily. Index on (vehicle_id, recorded_at).

─────────────────────────────────────────────
DATA RETENTION (future)
─────────────────────────────────────────────
In a future version add a configurable retention policy:
    - Keep full resolution for 7 days
    - Downsample to 1 record/minute for 90 days
    - Delete records older than 90 days

V1 keeps everything.

RELATIONSHIPS
-------------
    TelemetryRecord → Vehicle  (many records belong to one vehicle)
"""

# Implementation goes here in Phase 7 (Real-time)
