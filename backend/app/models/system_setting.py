"""
models/system_setting.py — System Configuration Settings Model
══════════════════════════════════════════════════════════════

PURPOSE
-------
Stores runtime-configurable system settings in the database so they
can be changed via the GCS admin UI without redeploying the application.

Replaces hard-coded constants scattered across the codebase.

─────────────────────────────────────────────
TABLE: system_settings
─────────────────────────────────────────────
    key         string, primary key — the setting name
    value       string — the setting value (always stored as string, cast on read)
    data_type   enum: STRING | INTEGER | FLOAT | BOOLEAN
                Used for validation and UI form type selection.
    description string — human-readable explanation shown in the admin UI
    updated_by  FK → users.id (nullable) — who last changed this
    updated_at  timestamp

─────────────────────────────────────────────
DEFAULT SETTINGS (seeded on first run)
─────────────────────────────────────────────

    KEY                             TYPE     DEFAULT   DESCRIPTION
    ─────────────────────────────────────────────────────────────────────
    map_default_lat                 FLOAT    23.8300   GCS map center latitude
    map_default_lon                 FLOAT    91.2800   GCS map center longitude
    map_default_zoom                INTEGER  13        GCS map zoom level
    telemetry_interval_seconds      INTEGER  2         How often simulator ticks
    battery_warning_threshold       FLOAT    20.0      % below which WARNING alert fires
    battery_critical_threshold      FLOAT    10.0      % below which CRITICAL alert fires
    waypoint_radius_metres          FLOAT    15.0      Distance to count waypoint reached
    max_telemetry_history_days      INTEGER  90        Days to retain telemetry records
    alert_auto_dismiss_hours        INTEGER  72        Hours before unacknowledged alerts expire
    max_vehicles_per_fleet          INTEGER  50        Safety limit per fleet

─────────────────────────────────────────────
WHY NOT JUST USE .env?
─────────────────────────────────────────────
.env is for secrets and deployment config (DB URL, JWT key, ports).
System settings are operational parameters that:
    - Should be changeable at runtime by an admin
    - Are displayed and edited in the GCS admin UI
    - Have history of who changed what

Rule of thumb:
    .env      → infrastructure config (how to connect to things)
    DB table  → operational config (how the system behaves)
"""

# Implementation goes here in Phase 1 (Foundation) — seed defaults immediately
