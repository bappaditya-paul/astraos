
"""
models/audit_log.py — Audit Log Database Model
════════════════════════════════════════════════

PURPOSE
-------
Defines the `audit_logs` table.

Every state-changing action (create, update, delete) is recorded here
immutably. This provides a complete history of who did what and when.

TABLE: audit_logs
-----------------
    id              UUID, primary key
    user_id         FK → users.id  (who performed the action)
    action          string — e.g. "CREATE_MISSION", "DELETE_VEHICLE", "LOGIN"
    resource_type   string — e.g. "mission", "vehicle", "fleet"
    resource_id     UUID (nullable) — which specific record was affected
    detail          JSON — extra context (e.g. changed fields, old/new values)
    ip_address      string — source IP of the request
    created_at      timestamp

EXAMPLE ENTRIES
---------------
    user_id: abc123  | action: CREATE_MISSION   | resource: mission/xyz789
    user_id: abc123  | action: UPDATE_VEHICLE   | resource: vehicle/drone01
    user_id: def456  | action: LOGIN            | resource: null
    user_id: def456  | action: ACKNOWLEDGE_ALERT| resource: alert/alr001

WHY THIS IS IMPORTANT
----------------------
- Regulatory compliance
- Debugging operational incidents
- Accountability in multi-operator environments

IMPORTANT: Audit logs are NEVER deleted or modified.
"""

# Implementation goes here in Phase 8 (Alerts + Audit)

