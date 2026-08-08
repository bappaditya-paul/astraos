
/**
 * frontend/src/types/index.ts — Shared TypeScript Types
 * ═══════════════════════════════════════════════════════
 *
 * PURPOSE
 * -------
 * Single source of truth for all TypeScript types used across
 * the frontend. These mirror the Pydantic schemas from the backend.
 *
 * TYPES (to be defined)
 * ----------------------
 *
 * // ── Auth ───────────────────────────────────────────────────────
 * type UserRole = 'ADMIN' | 'OPERATOR' | 'VIEWER'
 *
 * interface User {
 *   id: string
 *   email: string
 *   full_name: string
 *   role: UserRole
 *   is_active: boolean
 * }
 *
 * // ── Vehicles ───────────────────────────────────────────────────
 * type VehicleType   = 'UAV' | 'UGV' | 'MARITIME'
 * type VehicleStatus = 'ONLINE' | 'OFFLINE' | 'MISSION' | 'ERROR' | 'MAINTENANCE'
 *
 * interface Vehicle {
 *   id: string
 *   name: string
 *   type: VehicleType
 *   status: VehicleStatus
 *   latitude: number
 *   longitude: number
 *   altitude: number
 *   battery: number
 *   created_at: string
 *   updated_at: string
 * }
 *
 * // ── Missions ───────────────────────────────────────────────────
 * type MissionStatus = 'PLANNED' | 'IN_PROGRESS' | 'COMPLETED' | 'ABORTED' | 'FAILED'
 *
 * interface Waypoint {
 *   id: string
 *   sequence: number
 *   latitude: number
 *   longitude: number
 *   altitude: number
 * }
 *
 * interface Mission {
 *   id: string
 *   name: string
 *   description?: string
 *   status: MissionStatus
 *   vehicle_id: string
 *   vehicle?: Vehicle
 *   waypoints: Waypoint[]
 *   created_by: string
 *   created_at: string
 *   updated_at: string
 * }
 *
 * // ── Fleets ─────────────────────────────────────────────────────
 * interface Fleet {
 *   id: string
 *   name: string
 *   description?: string
 *   vehicles: Vehicle[]
 *   created_at: string
 * }
 *
 * // ── Alerts ─────────────────────────────────────────────────────
 * type AlertSeverity = 'INFO' | 'WARNING' | 'CRITICAL'
 * type AlertCategory = 'BATTERY' | 'LINK_LOST' | 'GEOFENCE' | 'MISSION' | 'SYSTEM'
 *
 * interface Alert {
 *   id: string
 *   vehicle_id?: string
 *   severity: AlertSeverity
 *   category: AlertCategory
 *   message: string
 *   is_acknowledged: boolean
 *   acknowledged_by?: string
 *   acknowledged_at?: string
 *   created_at: string
 * }
 *
 * // ── Dashboard ──────────────────────────────────────────────────
 * interface DashboardSummary {
 *   total_vehicles: number
 *   online: number
 *   offline: number
 *   error: number
 *   active_missions: number
 *   total_missions: number
 *   total_fleets: number
 *   active_alerts: number
 *   critical_alerts: number
 * }
 *
 * // ── WebSocket Telemetry ────────────────────────────────────────
 * interface TelemetryMessage {
 *   type: 'telemetry'
 *   data: {
 *     vehicle_id: string
 *     name: string
 *     latitude: number
 *     longitude: number
 *     altitude: number
 *     battery: number
 *     status: VehicleStatus
 *   }
 *   timestamp: string
 * }
 */

// Implementation goes here in Phase 2 (Authentication)
export {}

