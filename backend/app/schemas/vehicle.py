"""
schemas/vehicle.py — Vehicle Pydantic Schemas
═══════════════════════════════════════════════

PURPOSE
-------
API data contract for vehicles and their capabilities.

SCHEMAS (to be implemented)
----------------------------

    CapabilitiesCreate / CapabilitiesResponse
        Nested schema for vehicle_capabilities.

        Fields:
            has_camera, has_thermal, has_lidar    bool
            has_gps, has_rtk_gps                  bool
            max_payload_kg                        float | None
            payload_description                   str | None
            supports_autonomous_flight            bool
            supports_return_to_home               bool
            supports_geofence                     bool
            max_flight_time_minutes               int | None
            max_range_km                          float | None

    VehicleCreate
        Used in: POST /api/v1/vehicles
        Fields:
            name            str (required)
            type            VehicleType (required)
            adapter_type    AdapterType (default: SIMULATOR)
            connection_uri  str | None
            serial_number   str | None
            firmware_version str | None
            latitude        float | None
            longitude       float | None
            capabilities    CapabilitiesCreate | None

    VehicleUpdate
        Used in: PATCH /api/v1/vehicles/{id}
        All fields optional (partial update).

    VehicleResponse
        Full vehicle data returned in GET responses.
        Includes nested capabilities object.

        Example:
            {
                "id": "uuid",
                "name": "Drone-01",
                "type": "UAV",
                "status": "ONLINE",
                "adapter_type": "SIMULATOR",
                "latitude": 23.83,
                "longitude": 91.28,
                "altitude": 120.0,
                "speed": 12.5,
                "heading": 45.0,
                "battery": 82.0,
                "capabilities": {
                    "has_camera": true,
                    "has_thermal": false,
                    "has_lidar": false,
                    "has_gps": true,
                    "has_rtk_gps": false,
                    "max_payload_kg": null,
                    "supports_autonomous_flight": true,
                    "supports_return_to_home": true,
                    "supports_geofence": false,
                    "max_flight_time_minutes": 25,
                    "max_range_km": 7.0
                },
                "created_at": "2025-01-01T00:00:00Z",
                "updated_at": "2025-01-01T01:00:00Z"
            }

    TelemetryHistoryResponse
        Used in: GET /api/v1/telemetry/{vehicle_id}/history
        Fields:
            recorded_at, latitude, longitude, altitude, speed, heading, battery
"""

# Implementation goes here in Phase 3 (Vehicle Management)
