
#!/usr/bin/env python3
"""
scripts/seed_db.py — Development Database Seeder
══════════════════════════════════════════════════

PURPOSE
-------
Populates the database with realistic development data so every
team member starts from the same state.

RUN AFTER migrations:
    alembic upgrade head
    python scripts/seed_db.py

WHAT IT CREATES
---------------
    3 users:
        admin@astraos.dev    (ADMIN)
        operator@astraos.dev (OPERATOR)
        viewer@astraos.dev   (VIEWER)

    5 vehicles:
        Drone-01   UAV     ONLINE   lat=23.8300 lon=91.2800  bat=91%
        Drone-02   UAV     ONLINE   lat=23.8410 lon=91.2950  bat=17%  ← triggers alert
        Drone-03   UAV     OFFLINE  lat=23.8220 lon=91.2710  bat=100%
        UGV-01     UGV     ONLINE   lat=23.8350 lon=91.2850  bat=78%
        Maritime-01 MARITIME MAINTENANCE lat=23.8100 lon=91.2600 bat=45%

    2 fleets:
        Northern Patrol  → Drone-01, Drone-02, UGV-01
        Coastal Survey   → Drone-03, Maritime-01

    2 missions:
        Survey Grid Alpha  → Drone-01  PLANNED   (4 waypoints)
        North Border Check → Drone-02  IN_PROGRESS (3 waypoints)

    1 alert:
        WARNING: Drone-02 battery low (17%)

HOW TO USE
----------
    cd backend
    python scripts/seed_db.py

To reset (wipe + reseed):
    python scripts/seed_db.py --reset
"""

# Implementation goes here in Phase 1 (Foundation)

