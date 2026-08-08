"""
adapters/factory.py — Adapter Factory
═══════════════════════════════════════

PURPOSE
-------
Returns the correct VehicleAdapter implementation for a given vehicle,
based on the vehicle's `adapter_type` field in the database.

This is the ONLY place in the codebase that knows about
all adapter implementations. Everything else uses VehicleAdapter (base).

─────────────────────────────────────────────────────────
FUNCTION (to be implemented)
─────────────────────────────────────────────────────────

    def get_adapter(adapter_type: str) -> VehicleAdapter:
        \"\"\"
        Returns a singleton adapter instance for the given type.
        \"\"\"
        match adapter_type:
            case "SIMULATOR":
                return SimulatorAdapter()
            case "MAVLINK":
                return MavlinkAdapter()     # ← added in V2
            case "ROS2":
                return ROS2Adapter()        # ← added in V2+
            case _:
                raise ValueError(f"Unknown adapter type: {adapter_type}")

USAGE (in TelemetryService)
----------------------------
    adapter = get_adapter(vehicle.adapter_type)
    telemetry = await adapter.get_telemetry(vehicle.id)

SINGLETON PATTERN
-----------------
Each adapter type is instantiated once and reused. Adapters maintain
their own internal state (open connections, position history, etc.)
without storing it in the database.
"""

# Implementation goes here in Phase 3 (Vehicle Management)
