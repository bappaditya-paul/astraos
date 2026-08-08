
"""
api/v1/vehicles.py — Vehicle HTTP Route Handlers
══════════════════════════════════════════════════

PURPOSE
-------
This is the DOOR of the backend for vehicle data.
It only handles HTTP — it does NOT contain business logic.

ROUTES (to be implemented)
---------------------------
    GET    /api/v1/vehicles
        Returns list of all vehicles.
        Auth: any logged-in user.

    POST   /api/v1/vehicles
        Creates a new vehicle.
        Auth: ADMIN only.
        Body: VehicleCreate schema.

    GET    /api/v1/vehicles/{vehicle_id}
        Returns one vehicle by ID.
        Auth: any logged-in user.
        Raises 404 if not found.

    PATCH  /api/v1/vehicles/{vehicle_id}
        Partially updates a vehicle.
        Auth: ADMIN only.

    DELETE /api/v1/vehicles/{vehicle_id}
        Deletes a vehicle.
        Auth: ADMIN only.
        Raises 409 if vehicle has an active mission.

PATTERN (each route follows this)
-----------------------------------
    1. Validate JWT (via Depends(get_current_user))
    2. Parse request body against schema
    3. Call vehicle_service.<function>()
    4. Return appropriate HTTP response
"""

# Implementation goes here in Phase 3 (Vehicle Management)

