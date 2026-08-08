
"""
services/vehicle_service.py — Vehicle Business Logic
═════════════════════════════════════════════════════

PURPOSE
-------
Contains all business logic for vehicle operations.
The API router calls this. This calls the repository.

THINK OF IT AS: "What are the rules of the operation?"

FUNCTIONS (to be implemented)
------------------------------
    get_all_vehicles(db) -> list[Vehicle]
        Returns all vehicles. No filtering in V1.

    get_vehicle_by_id(db, vehicle_id) -> Vehicle
        Returns one vehicle. Raises 404 if not found.

    create_vehicle(db, data: VehicleCreate, current_user) -> Vehicle
        1. Checks current_user is ADMIN (raises 403 if not)
        2. Creates the vehicle record
        3. Writes an audit log entry: "CREATE_VEHICLE"
        4. Returns the new vehicle

    update_vehicle(db, vehicle_id, data: VehicleUpdate, current_user) -> Vehicle
        1. Checks vehicle exists
        2. Checks current_user is ADMIN
        3. Updates fields
        4. Writes audit log
        5. Returns updated vehicle

    delete_vehicle(db, vehicle_id, current_user) -> None
        1. Checks vehicle exists
        2. Checks current_user is ADMIN
        3. Checks vehicle has no active missions (raises 409 if busy)
        4. Deletes vehicle
        5. Writes audit log

WHY NOT PUT THIS IN THE ROUTER?
---------------------------------
The router should only handle HTTP concerns (request parsing, response codes).
Business rules belong in the service so they can be:
  - Tested independently
  - Reused from other services
  - Swapped without changing the API surface
"""

# Implementation goes here in Phase 3 (Vehicle Management)

