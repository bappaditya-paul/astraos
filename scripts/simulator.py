
#!/usr/bin/env python3
"""
scripts/simulator.py — Vehicle Telemetry Simulator
════════════════════════════════════════════════════

PURPOSE
-------
Simulates real drone telemetry for development and demonstration.

In V1 we have no real vehicles. This script pretends to be a fleet
of drones by generating realistic GPS movement and battery drain,
then pushing updates to the backend via WebSocket.

HOW IT WORKS
------------
Every SIMULATOR_INTERVAL_SECONDS (default: 2s), for each vehicle:

1. Read current GPS position from the DB
2. Apply a small random offset to lat/lon (simulating movement)
3. Apply a small battery drain (−0.05% per tick)
4. Update the vehicle record in the DB
5. Push a telemetry message via WebSocket to all GCS clients

If battery < 20%: creates a WARNING alert.
If battery < 10%: creates a CRITICAL alert (once per threshold crossing).

SIMULATED MOVEMENT
------------------
    Drone starts at:  lat=23.8300, lon=91.2800 (Agartala, India)
    Each tick moves:  ±0.0002° lat/lon (≈ 22m per tick)
    This creates a natural-looking drift pattern on the map.

HOW TO RUN
----------
    cd backend
    python scripts/simulator.py

    Or in the background:
    python scripts/simulator.py &

DEPENDENCIES
------------
Requires backend app to be running (WebSocket endpoint must be up).
Reads DATABASE_URL from environment.

V2 NOTE
-------
In V2, this simulator is replaced by the real ROS 2 + PX4 MAVLink
bridge. The WebSocket message format stays the same so the frontend
needs no changes.
"""

# Implementation goes here in Phase 7 (Real-time)

