
# AstraOS V1 — Architecture Deep Dive

## 1. The Golden Rule

```
Frontend NEVER talks directly to PostgreSQL.
```

All data flows through the FastAPI backend:

```
React
  ↓  HTTP (REST) or WebSocket
FastAPI
  ↓
Service Layer (business logic)
  ↓
Repository Layer (DB queries)
  ↓
PostgreSQL
```

---

## 2. Vehicle Adapter Interface (Core Architectural Rule)

AstraOS is designed to support many vehicle communication protocols.
The adapter interface ensures the backend is **protocol-agnostic**.

```
              AstraOS Backend
                   │
          VehicleAdapter (base.py)
          │   get_telemetry()
          │   send_command()
          │   is_connected()
                   │
      ┌───────────┼───────────┐
      ↓             ↓             ↓
 SimulatorAdapter  MavlinkAdapter  ROS2Adapter
   (V1)               (V2)          (V2+)
```

The factory picks the right adapter based on `vehicle.adapter_type`:
```
match vehicle.adapter_type:
    "SIMULATOR" → SimulatorAdapter
    "MAVLINK"   → MavlinkAdapter    (V2)
    "ROS2"      → ROS2Adapter       (V2+)
```

The frontend and all services call only the abstract interface.
Swapping from simulator to real drones = **add one file, change one DB field**.

---

## 3. Layer Responsibilities

| Layer | Files | Job |
|---|---|---|
| **API Router** | `api/v1/*.py` | Parse HTTP request → call service → return response |
| **Service** | `services/*.py` | Apply business rules, validate state, call repository |
| **Repository** | `repositories/*.py` | Write raw SQLAlchemy queries, nothing else |
| **Model** | `models/*.py` | Define PostgreSQL table structure |
| **Schema** | `schemas/*.py` | Define JSON input/output shapes |

---

## 4. Request Lifecycle Example

```
POST /api/v1/missions
Body: { "name": "Survey Alpha", "vehicle_id": "uuid", "waypoints": [...] }

1.  FastAPI router (missions.py)
      ↓ validates body against MissionCreate schema
      ↓ extracts current_user from JWT

2.  MissionService.create_mission()
      ↓ checks current_user is ADMIN or OPERATOR
      ↓ calls vehicle_repo.get_by_id(vehicle_id)
      ↓ checks vehicle.status == ONLINE (not busy)
      ↓ calls mission_repo.create_with_waypoints()
      ↓ calls vehicle_repo.update(status=MISSION)
      ↓ writes audit log

3.  MissionRepository.create_with_waypoints()
      ↓ INSERT INTO missions (...)
      ↓ INSERT INTO mission_waypoints (...) × N
      ↓ all inside one DB transaction

4.  Returns Mission object → serialized to JSON → 201 Created
```

---

## 5. Telemetry Flow (Updated)

```
SimulatorAdapter.get_telemetry()   ← V1
        │
        ↓
TelemetryService.run_telemetry_loop()   (asyncio background task)
        │
        │ for each vehicle every N seconds:
        ├─────────────────────────────┐
        ↓                              ↓
VehicleRepository              TelemetryRepository
(update current state:         (INSERT new history record:
 latitude, longitude,           lat, lon, alt, speed,
 altitude, battery)             heading, battery, timestamp)
        │
        ↓
WebSocketManager.broadcast()
        │
        ↓
React GCS → Zustand store → map marker moves

    Also checks:
      └─ alert_service.check_vehicle_alerts()  ← battery warnings
      └─ mission_service.check_waypoint_progress()  ← updates progress %
```

---

## 6. Authentication Flow

```
scripts/simulator.py   (runs as separate process)
      │
      │  every 2 seconds, for each vehicle:
      │    lat += random_offset
      │    lon += random_offset
      │    battery -= 0.05
      │    UPDATE vehicles SET lat=..., lon=..., battery=...
      │
      ↓
FastAPI WebSocket endpoint (/ws/telemetry)
      │
      ↓
websocket/manager.py
      │  broadcast JSON to all connected clients
      ↓
React (useTelemetry hook)
      │
      ↓
Zustand store updates vehicle positions
      │
      ↓
Leaflet map re-renders marker positions
```

---

## 6. Authentication Flow

```
POST /api/v1/auth/login
  { email: "admin@astraos.dev", password: "..." }

  1. Find user by email in DB
  2. bcrypt.verify(password, user.hashed_password)
  3. If OK → create JWT:
       {
         sub: user.id,
         role: "ADMIN",
         exp: now + 60min
       }
  4. Return { access_token: "eyJ...", token_type: "bearer" }

All subsequent requests:
  Authorization: Bearer eyJ...

  FastAPI reads this header, decodes JWT, loads User from DB,
  passes User object to every route handler that needs it.
```

---

## 7. Database Diagram

```
users
  id | email | hashed_password | full_name | role | is_active

vehicles
  id | name | type | status | adapter_type | connection_uri
     | latitude | longitude | altitude | speed | heading | battery

vehicle_capabilities  (one-to-one with vehicles)
  id | vehicle_id | has_camera | has_thermal | has_lidar | has_gps | has_rtk_gps
     | max_payload_kg | supports_autonomous_flight | supports_return_to_home
     | supports_geofence | max_flight_time_minutes | max_range_km

fleets
  id | name | description

fleet_vehicles (join table)
  fleet_id (FK→fleets) | vehicle_id (FK→vehicles)

missions
  id | name | status | vehicle_id (FK→vehicles) | created_by (FK→users)
     | current_waypoint_sequence | progress_percent | started_at | completed_at

mission_waypoints
  id | mission_id (FK→missions) | sequence | latitude | longitude | altitude | reached_at

telemetry_records  ← NEW
  id | vehicle_id (FK→vehicles) | recorded_at
     | latitude | longitude | altitude | speed | heading | battery | adapter_type

system_settings  ← NEW
  key (PK) | value | data_type | description | updated_by | updated_at

alerts
  id | vehicle_id (FK→vehicles, nullable) | severity | category | message
     | is_acknowledged | acknowledged_by (FK→users, nullable)

audit_logs
  id | user_id (FK→users) | action | resource_type | resource_id | detail | created_at
```

---

## 8. Frontend State Management

```
Zustand Store (src/store/)
│
├── authStore      → current user, JWT token
├── vehicleStore   → list of vehicles, live telemetry updates
├── missionStore   → list of missions
├── fleetStore     → list of fleets
└── alertStore     → active alerts, unacknowledged count

React Query (@tanstack/react-query)
  Used for server state:
  → fetching lists (vehicles, missions, fleets)
  → caching and background refetching
  → mutation state (creating, updating, deleting)

Zustand
  Used for client state:
  → auth token
  → live WebSocket telemetry updates (bypass React Query here)
  → UI state (selected vehicle, active sidebar item)
```

---

## 8. Why This Architecture Scales to V2

In V2, when real drones connect:

```
The simulator.py is simply replaced by the ROS 2 / MAVLink bridge.

The bridge publishes to the same WebSocket manager.
The frontend changes NOTHING.
The DB schema changes NOTHING.
Only the data source changes.
```

This is why the architecture separates concerns cleanly from day one.

