
"""
tests/test_missions.py — Mission API Tests
═══════════════════════════════════════════

TEST CASES (to be implemented)
--------------------------------
    test_create_mission_with_waypoints
        POST /api/v1/missions with valid data → 201 Created with waypoints

    test_create_mission_with_busy_vehicle
        POST /api/v1/missions when vehicle is already MISSION → 409 Conflict

    test_create_mission_with_offline_vehicle
        POST /api/v1/missions when vehicle is OFFLINE → 409 Conflict

    test_abort_mission
        PATCH /api/v1/missions/{id} with status=ABORTED → vehicle freed up

    test_get_mission_with_waypoints
        GET /api/v1/missions/{id} → includes ordered waypoints list
"""

# Tests go here in Phase 4 (Mission Planning)

