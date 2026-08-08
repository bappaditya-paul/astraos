
"""
models/vehicle.py — Vehicle Database Model
═══════════════════════════════════════════

PURPOSE
-------
Defines the `vehicles` and `vehicle_capabilities` tables.

AstraOS is designed to support many OEM vehicle types. This model
separates static identity/capabilities from dynamic telemetry state.

─────────────────────────────────────────────
TABLE: vehicles
─────────────────────────────────────────────
    id              UUID, primary key
    name            human-readable name, e.g. "Drone-01"
    type            enum: UAV | UGV | MARITIME
    status          enum: ONLINE | OFFLINE | MISSION | ERROR | MAINTENANCE

    # Live telemetry (updated by simulator V1 / real vehicle V2+)
    latitude        float — current GPS latitude
    longitude       float — current GPS longitude
    altitude        float — current altitude in metres
    speed           float — current ground speed in m/s
    heading         float — compass heading 0–360°
    battery         float — battery percentage 0.0–100.0

    # Connection abstraction (which adapter handles this vehicle)
    adapter_type    enum: SIMULATOR | MAVLINK | ROS2 | OEM
                    In V1 all vehicles use SIMULATOR.
                    In V2 real vehicles will use MAVLINK or ROS2.
                    The backend code never needs to change — only the adapter.

    connection_uri  string (nullable)
                    For MAVLINK:   "udp://192.168.1.100:14550"
                    For ROS2:      "ros2://drone_01_node"
                    For SIMULATOR: null (managed by simulator.py)

    serial_number   string (nullable) — physical hardware ID
    firmware_version string (nullable) — reported by real vehicle in V2

    created_at      timestamp
    updated_at      timestamp

─────────────────────────────────────────────
TABLE: vehicle_capabilities
─────────────────────────────────────────────
One row per vehicle. Describes what hardware the vehicle has.

    id              UUID, primary key
    vehicle_id      FK → vehicles.id (one-to-one)

    # Sensors
    has_camera          bool — RGB camera mounted
    has_thermal         bool — thermal / IR camera
    has_lidar           bool — LiDAR sensor
    has_gps             bool — GPS receiver (almost always true)
    has_rtk_gps         bool — high-precision RTK GPS

    # Payload
    max_payload_kg      float (nullable) — max carry weight
    payload_description string (nullable) — free text, e.g. "Delivery box mount"

    # Autonomy
    supports_autonomous_flight  bool — can fly pre-planned missions
    supports_return_to_home     bool — RTH failsafe capability
    supports_geofence           bool — on-board geofence enforcement

    # Endurance
    max_flight_time_minutes     int (nullable)
    max_range_km                float (nullable)

STATUS MEANINGS
---------------
    ONLINE      — Vehicle is connected and idle
    OFFLINE     — Vehicle is not reachable
    MISSION     — Vehicle is actively executing a mission
    ERROR       — Vehicle reported a fault
    MAINTENANCE — Vehicle is flagged out of service

ADAPTER TYPES
-------------
    SIMULATOR   — V1: simulated by scripts/simulator.py
    MAVLINK     — V2: real drone via MAVLink / PX4
    ROS2        — V2+: ROS 2 node bridge
    OEM         — Future: vendor-specific proprietary protocol

RELATIONSHIPS
-------------
    Vehicle ─── VehicleCapabilities  (one-to-one)
    Vehicle ──< Mission              (one vehicle → many missions)
    Vehicle ──< TelemetryRecord      (one vehicle → many history records)
    Vehicle ↔── Fleet                (via fleet_vehicles join table)
"""

# Implementation goes here in Phase 3 (Vehicle Management)

