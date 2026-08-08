
"""
models/fleet.py — Fleet & Fleet-Vehicle Join Table Models
══════════════════════════════════════════════════════════

PURPOSE
-------
Defines the `fleets` and `fleet_vehicles` tables.

TABLE: fleets
-------------
    id          UUID, primary key
    name        e.g. "Northern Patrol Group"
    description optional free-text
    created_at  timestamp
    updated_at  timestamp

TABLE: fleet_vehicles  (many-to-many join)
------------------------------------------
    fleet_id    FK → fleets.id
    vehicle_id  FK → vehicles.id
    added_at    timestamp — when the vehicle was added to this fleet

WHY A JOIN TABLE?
-----------------
A vehicle can belong to multiple fleets.
A fleet can contain multiple vehicles.
This many-to-many relationship requires a join table.

    Fleet "Northern Group"  ──┬──  Drone-01
                              ├──  Drone-02
                              └──  UGV-01

    Fleet "Coastal Survey"  ──┬──  Drone-02
                              └──  Maritime-01
"""

# Implementation goes here in Phase 5 (Fleet Management)

