
/**
 * frontend/src/services/api.ts — Centralized API Client
 * ═══════════════════════════════════════════════════════
 *
 * PURPOSE
 * -------
 * This is the ONLY place in the frontend that directly calls the
 * FastAPI backend. All other code imports functions from here.
 *
 * THINK OF IT AS: "Frontend's door to the backend"
 *
 * HOW IT WORKS
 * ------------
 * Uses axios with a pre-configured base URL and automatic
 * JWT token injection on every request.
 *
 * USAGE (in any React component or hook)
 * ----------------------------------------
 *   import { api } from '@/services/api'
 *
 *   const vehicles = await api.vehicles.getAll()
 *   const mission  = await api.missions.create({ name: '...', ... })
 *
 * FUNCTIONS (to be implemented)
 * --------------------------------
 *   api.auth.login(email, password)       → TokenResponse
 *   api.auth.me()                         → UserResponse
 *
 *   api.vehicles.getAll()                 → Vehicle[]
 *   api.vehicles.getById(id)              → Vehicle
 *   api.vehicles.create(data)             → Vehicle
 *   api.vehicles.update(id, data)         → Vehicle
 *   api.vehicles.delete(id)              → void
 *
 *   api.missions.getAll()                 → Mission[]
 *   api.missions.getById(id)              → Mission
 *   api.missions.create(data)             → Mission
 *   api.missions.update(id, data)         → Mission
 *   api.missions.delete(id)              → void
 *
 *   api.fleets.getAll()                   → Fleet[]
 *   api.fleets.getById(id)               → Fleet
 *   api.fleets.create(data)              → Fleet
 *   api.fleets.update(id, data)          → Fleet
 *   api.fleets.delete(id)               → void
 *
 *   api.alerts.getAll()                  → Alert[]
 *   api.alerts.acknowledge(id)           → Alert
 *
 *   api.dashboard.getSummary()           → DashboardSummary
 *
 * WebSocket is handled separately in: src/hooks/useTelemetry.ts
 */

// Implementation goes here in Phase 3 (Vehicle Management)
export {}

