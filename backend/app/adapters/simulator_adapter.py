"""
adapters/simulator_adapter.py — Simulated Vehicle Adapter (V1)
═══════════════════════════════════════════════════════════════

PURPOSE
-------
The V1 implementation of VehicleAdapter.

This adapter simulates vehicle telemetry without any real hardware.
It generates realistic GPS movement and battery drain to power the
live map, telemetry graphs, and alert system.

All simulated vehicles in V1 use this adapter.
When V2 is built, new adapters (MavlinkAdapter, ROS2Adapter) will
be added alongside this one — this file is NOT deleted.

INHERITS FROM: adapters/base.py → VehicleAdapter

─────────────────────────────────────────────────────────
HOW SIMULATION WORKS
─────────────────────────────────────────────────────────

connect(vehicle_id)
    Marks the vehicle as "connected" in memory.
    No socket, no process — just a state flag.

get_telemetry(vehicle_id)
    Reads the vehicle's last known position from memory.
    Applies a small random walk to simulate movement:
        new_lat = last_lat + random.uniform(-0.0002, 0.0002)
        new_lon = last_lon + random.uniform(-0.0002, 0.0002)
        new_alt = last_alt + random.uniform(-2.0, 2.0)
        speed   = random.uniform(8.0, 15.0)  # m/s
        heading = recalculate from position delta
        battery = last_battery - 0.05         # drain per tick

    Returns TelemetryData.

send_command(vehicle_id, command)
    For LAND: sets altitude → 0, status → ONLINE.
    For RTH:  plots direct path back to home coordinates.
    For ABORT_MISSION: sets vehicle status → ONLINE.
    All commands are acknowledged immediately (simulated ACK).

is_connected(vehicle_id)
    Returns True if vehicle is in the active connections dict.

─────────────────────────────────────────────────────────
SIMULATION CONFIGURATION
─────────────────────────────────────────────────────────
These values come from system_settings (not hard-coded):
    telemetry_interval      — how often telemetry ticks (default 2s)
    battery_warning_threshold  — default 20%
    battery_critical_threshold — default 10%

─────────────────────────────────────────────────────────
V2 REPLACEMENT NOTE
─────────────────────────────────────────────────────────
In V2, for a real PX4 drone:
1. Create adapters/mavlink_adapter.py
2. Implement the same VehicleAdapter interface
3. Change the vehicle's adapter_type field to "MAVLINK"

The telemetry service, WebSocket manager, and frontend change NOTHING.
"""

# Implementation goes here in Phase 7 (Real-time) — replaces scripts/simulator.py
