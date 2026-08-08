
"""
models/alert.py — Alert Database Model
══════════════════════════════════════════

PURPOSE
-------
Defines the `alerts` table.

Alerts are system-generated notifications triggered by vehicle
conditions or mission events (e.g. low battery, lost link, fault).

TABLE: alerts
-------------
    id              UUID, primary key
    vehicle_id      FK → vehicles.id (nullable — some alerts are system-wide)
    severity        enum: INFO | WARNING | CRITICAL
    category        enum: BATTERY | LINK_LOST | GEOFENCE | MISSION | SYSTEM
    message         human-readable description, e.g. "Drone-01 battery at 12%"
    is_acknowledged bool — has an operator acknowledged this alert?
    acknowledged_by FK → users.id (nullable)
    acknowledged_at timestamp (nullable)
    created_at      timestamp

SEVERITY LEVELS
---------------
    INFO      — informational, no immediate action needed
    WARNING   — operator should be aware, investigate soon
    CRITICAL  — immediate action required

HOW ALERTS ARE GENERATED (V1)
------------------------------
The simulator checks each vehicle's simulated battery level.
If battery < 20%, it creates a WARNING alert.
If battery < 10%, it creates a CRITICAL alert.

In V2, real telemetry data triggers alerts via the MAVLink bridge.
"""

# Implementation goes here in Phase 8 (Alerts + Audit)

