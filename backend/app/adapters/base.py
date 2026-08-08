"""
adapters/base.py — Vehicle Adapter Abstract Base Interface
═══════════════════════════════════════════════════════════

PURPOSE
-------
Defines the abstract contract that ALL vehicle communication
adapters must implement.

This is the architectural core of AstraOS's vehicle abstraction.
Every adapter — simulator, MAVLink, ROS 2, or OEM — must implement
this interface. The rest of the system (services, WebSocket manager,
telemetry service) only ever talks to this interface, never to a
specific adapter directly.

THINK OF IT AS
--------------
A universal plug standard.

    AstraOS Backend
         │
    VehicleAdapter  ← this file defines the shape of the plug
         │
    ┌────┴─────┬──────────────┐
    │          │              │
Simulator   MAVLink         ROS2
(V1)        (V2)            (V2+)

WHY THIS MATTERS
-----------------
Without this abstraction:
    - Simulator code leaks into services
    - Moving to real drones requires rewriting services
    - You cannot test services independently of communication protocol

With this abstraction:
    - Services are completely unaware of HOW a vehicle communicates
    - Swapping simulator → MAVLink only requires a new adapter file
    - Services and the adapter can be tested independently

─────────────────────────────────────────────────────────
ABSTRACT INTERFACE: VehicleAdapter
─────────────────────────────────────────────────────────

    async def connect(vehicle_id: str) -> None
        Establish connection to the vehicle.
        For simulator: no-op (always "connected").
        For MAVLink: open UDP/TCP socket to vehicle.
        For ROS2: subscribe to vehicle's ROS topics.

    async def disconnect(vehicle_id: str) -> None
        Close the connection gracefully.

    async def get_telemetry(vehicle_id: str) -> TelemetryData
        Fetch the latest telemetry snapshot from the vehicle.
        Returns:
            TelemetryData(
                vehicle_id  = str,
                latitude    = float,
                longitude   = float,
                altitude    = float,
                speed       = float,
                heading     = float,
                battery     = float,
                timestamp   = datetime,
            )
        For simulator: generates fake values.
        For MAVLink: reads from the last MAVLink heartbeat/position message.

    async def send_command(vehicle_id: str, command: VehicleCommand) -> bool
        Send a command to the vehicle.
        Commands: ARM | DISARM | TAKEOFF | LAND | RTH | GOTO | ABORT_MISSION
        For simulator: updates simulated state.
        For MAVLink: sends MAVLink command message.
        Returns True if command was accepted.

    def is_connected(vehicle_id: str) -> bool
        Returns True if the vehicle is currently reachable.

─────────────────────────────────────────────────────────
DATACLASSES
─────────────────────────────────────────────────────────

    @dataclass
    class TelemetryData:
        vehicle_id: str
        latitude:   float
        longitude:  float
        altitude:   float
        speed:      float
        heading:    float
        battery:    float
        timestamp:  datetime

    @dataclass
    class VehicleCommand:
        command_type: str   # "TAKEOFF" | "LAND" | "RTH" | "GOTO" | ...
        params: dict        # command-specific parameters

─────────────────────────────────────────────────────────
HOW ADAPTERS ARE SELECTED (runtime)
─────────────────────────────────────────────────────────

When the telemetry service starts up:

    vehicle = await vehicle_repo.get_by_id(vehicle_id)

    match vehicle.adapter_type:
        case "SIMULATOR" → use SimulatorAdapter
        case "MAVLINK"   → use MavlinkAdapter
        case "ROS2"      → use ROS2Adapter

This logic lives in adapters/factory.py.
"""

# Implementation goes here in Phase 3 (Vehicle Management)
