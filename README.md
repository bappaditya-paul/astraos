
# 🛰️ AstraOS — Ground Control Software Platform

> **AstraOS** is an open-source, modular Ground Control System (GCS) for managing unmanned vehicles — UAVs, UGVs, and maritime platforms — at scale.

---

## 📌 Version

**Current: V1 — Software Platform Foundation**

V1 is the complete software backbone: authentication, vehicle management, mission planning, fleet management, real-time telemetry via WebSocket, alerts, and audit logs.

> No real drones yet. V1 uses a simulated telemetry engine. Real robotics (ROS 2, Zenoh, PX4) arrives in V2.

---

## 🚀 What You Can Do in V1

| Feature | Status |
|---|---|
| Login / Authentication (JWT) | ✅ |
| Role-based access (Admin, Operator, Viewer) | ✅ |
| Dashboard overview | ✅ |
| Vehicle management (CRUD) | ✅ |
| **Vehicle capabilities** (camera, thermal, lidar, payload, autonomy) | ✅ |
| **Vehicle adapter interface** (Simulator → MAVLink/ROS2 in V2, zero frontend change) | ✅ |
| Mission creation with waypoints | ✅ |
| **Mission execution tracking** (progress %, current waypoint, started/completed timestamps) | ✅ |
| Fleet management | ✅ |
| Live map with vehicle positions | ✅ |
| Real-time telemetry (WebSocket) | ✅ |
| **Telemetry history** (path, battery graph, altitude graph, mission replay) | ✅ |
| Alerts system | ✅ |
| Audit log | ✅ |
| Simulated telemetry engine | ✅ |
| **System settings** (runtime-configurable thresholds, intervals, map defaults) | ✅ |
| **Health endpoints** (`/health`, `/health/live`, `/health/ready`) | ✅ |

---

## 🛠️ Technology Stack

| Layer | Technology | Why |
|---|---|---|
| Frontend | React + TypeScript | Type-safe UI, scales to complex mission planning |
| Styling | Tailwind CSS | Rapid, consistent UI development |
| Backend | Python + FastAPI | Fast async API, clean structure |
| Database | PostgreSQL | Reliable relational data for missions/fleets |
| ORM | SQLAlchemy | Pythonic DB access with relationships |
| Validation | Pydantic | Strict schema enforcement |
| Migrations | Alembic | Safe, versioned DB schema changes |
| Real-time | WebSocket | Live telemetry push to GCS |
| Auth | JWT | Stateless, role-based access |
| Dev containers | Docker | Reproducible local environment |
| Backend tests | Pytest | Unit + integration tests |
| Frontend tests | Vitest | Component + page tests |

---

## 📁 Repository Structure

```
astraos/
│
├── README.md                   ← You are here
├── docker-compose.yml          ← Spins up PostgreSQL for dev
├── .env.example                ← Environment variable template
│
├── backend/                    ← FastAPI backend (Python)
│   ├── pyproject.toml          ← Python dependencies & project config
│   ├── app/
│   │   ├── main.py             ← FastAPI app entry point
│   │   ├── api/v1/             ← HTTP route handlers
│   │   │   ├── auth.py
│   │   │   ├── vehicles.py
│   │   │   ├── missions.py
│   │   │   ├── fleets.py
│   │   │   ├── alerts.py
│   │   │   ├── dashboard.py
│   │   │   ├── telemetry.py    ← NEW: history queries for graphs/replay
│   │   │   ├── settings.py     ← NEW: runtime system config
│   │   │   └── health.py       ← NEW: liveness + readiness probes
│   │   ├── adapters/           ← NEW: vehicle communication abstraction
│   │   │   ├── base.py         ← Abstract VehicleAdapter interface
│   │   │   ├── factory.py      ← Returns correct adapter per vehicle type
│   │   │   └── simulator_adapter.py  ← V1 simulated telemetry
│   │   ├── core/               ← Config, security, shared deps
│   │   ├── models/             ← SQLAlchemy DB table definitions
│   │   │   ├── user.py, vehicle.py (+ capabilities), mission.py
│   │   │   ├── fleet.py, alert.py, audit_log.py
│   │   │   ├── telemetry.py    ← NEW: time-series telemetry history
│   │   │   └── system_setting.py  ← NEW: runtime config store
│   │   ├── schemas/            ← Pydantic request/response models
│   │   ├── services/           ← Business logic layer
│   │   │   ├── auth_service.py, vehicle_service.py, mission_service.py
│   │   │   ├── fleet_service.py, alert_service.py
│   │   │   ├── telemetry_service.py  ← NEW: adapter → DB + WebSocket coordinator
│   │   │   └── settings_service.py  ← NEW: cached settings access
│   │   ├── repositories/       ← Database access layer
│   │   │   └── telemetry_repository.py  ← NEW: time-series queries
│   │   ├── database/           ← DB session & base setup
│   │   └── websocket/          ← WebSocket connection manager
│   ├── migrations/             ← Alembic migration files
│   └── tests/                  ← Pytest test suite
│
├── frontend/                   ← React + TypeScript GCS UI
│   ├── package.json
│   └── src/
│       ├── app/                ← Router & global providers
│       ├── pages/              ← Full-screen page components
│       ├── components/         ← Reusable UI components
│       ├── services/           ← API client (axios/fetch)
│       ├── hooks/              ← Custom React hooks
│       ├── types/              ← TypeScript type definitions
│       └── store/              ← Global state management
│
├── database/
│   └── init/                   ← DB seed scripts (dev data)
│
├── docs/
│   └── architecture/           ← Architecture diagrams & docs
│
└── scripts/                    ← Dev helper scripts
```

---

## 🧠 Architecture

### How a Request Flows

When the frontend asks **"Give me all vehicles"**, this is what happens:

```
React (frontend)
      │  HTTP GET /api/v1/vehicles
      ▼
  FastAPI Router  (api/v1/vehicles.py)
      │
      ▼
  VehicleService  (services/vehicle_service.py)
      │  business logic, validation
      ▼
  VehicleRepository  (repositories/vehicle_repository.py)
      │  SQL query
      ▼
  PostgreSQL
      │
      ▼
  JSON Response  ──► React
```

### Real-Time Telemetry Flow

```
Simulator  (scripts/simulator.py)
      │  generates fake GPS, battery, altitude
      ▼
  FastAPI Backend
      │
      ▼
  WebSocket Manager  (websocket/manager.py)
      │  broadcasts to connected clients
      ▼
  React GCS  ──► Map updates in real time
```

---

## 🗄️ Database Schema

### Tables

| Table | Purpose |
|---|---|
| `users` | Authenticated operators and admins |
| `vehicles` | UAV/UGV/Maritime vehicle records (with adapter type + connection URI) |
| `vehicle_capabilities` | Per-vehicle hardware spec (camera, lidar, payload, autonomy) |
| `fleets` | Named groups of vehicles |
| `fleet_vehicles` | Many-to-many: fleet ↔ vehicle |
| `missions` | Named mission with vehicle, progress %, and execution timestamps |
| `mission_waypoints` | Ordered GPS waypoints with individual `reached_at` timestamps |
| `telemetry_records` | **NEW** Time-series log of all vehicle positions and sensor data |
| `system_settings` | **NEW** Runtime-configurable operational parameters |
| `alerts` | System-generated alerts (battery, fault, etc.) |
| `audit_logs` | Immutable log of every state-changing action |

### Relationships

```
Fleet  ──< fleet_vehicles >──  Vehicle
                                   │
                               Mission
                                   │
                           mission_waypoints
```

---

## 🔐 Roles & Permissions

| Action | Admin | Operator | Viewer |
|---|---|---|---|
| View all data | ✅ | ✅ | ✅ |
| Create vehicles | ✅ | ❌ | ❌ |
| Create missions | ✅ | ✅ | ❌ |
| Delete vehicles | ✅ | ❌ | ❌ |
| Manage users | ✅ | ❌ | ❌ |
| Acknowledge alerts | ✅ | ✅ | ❌ |

---

## 🌐 API Reference (V1)

Base URL: `http://localhost:8000/api/v1`

### Auth
```
POST   /auth/login                           Login, returns JWT
GET    /auth/me                              Get current user info
```

### Health
```
GET    /health                               Full system health (no auth)
GET    /health/live                          Liveness probe (no auth)
GET    /health/ready                         Readiness probe (no auth)
```

### Vehicles
```
GET    /vehicles                             List all vehicles (with capabilities)
POST   /vehicles                             Create vehicle + capabilities
GET    /vehicles/{id}                        Get vehicle details
PATCH  /vehicles/{id}                        Update vehicle
DELETE /vehicles/{id}                        Delete vehicle
```

### Missions
```
GET    /missions                             List all missions
POST   /missions                             Create mission with waypoints
GET    /missions/{id}                        Get mission + progress + waypoints
PATCH  /missions/{id}                        Update (e.g. abort)
DELETE /missions/{id}                        Delete mission
```

### Fleets
```
GET    /fleets                               List all fleets
POST   /fleets                               Create a fleet
GET    /fleets/{id}                          Get fleet details
PATCH  /fleets/{id}                          Update fleet
DELETE /fleets/{id}                          Delete fleet
```

### Alerts
```
GET    /alerts                               List alerts
PATCH  /alerts/{id}/ack                      Acknowledge alert
```

### Dashboard
```
GET    /dashboard/summary                    System-wide summary stats
```

### Telemetry History ← NEW
```
GET    /telemetry/{vehicle_id}/history       Query history (start/end params)
GET    /telemetry/{vehicle_id}/latest        Latest snapshot (pre-WebSocket load)
GET    /telemetry/missions/{mission_id}/replay  Mission path replay
```

### System Settings ← NEW
```
GET    /settings                             List all settings (ADMIN)
GET    /settings/{key}                       Get one setting (ADMIN)
PATCH  /settings/{key}                       Update one setting (ADMIN)
```

### WebSocket
```
WS     /ws/telemetry                         Live vehicle telemetry stream
```

---

## 🖥️ GCS UI Layout

```
┌──────────────────────────────────────────────────────┐
│  🛰️ ASTRAOS                         Bappa  ● Online  │
├──────────────┬───────────────────────────────────────┤
│              │                                       │
│  Dashboard   │   Vehicles: 12   Active Missions: 4   │
│              │                                       │
│  Vehicles    │  ┌─────────────────────────────────┐  │
│              │  │                                 │  │
│  Missions    │  │           LIVE MAP              │  │
│              │  │                                 │  │
│  Fleets      │  │   🚁 Drone-01    🚁 Drone-03   │  │
│              │  │                                 │  │
│  Alerts      │  └─────────────────────────────────┘  │
│              │                                       │
│  Settings    │  ⚠  Drone-02 — Battery Low (18%)      │
│              │  ℹ  Mission Alpha — Completed          │
└──────────────┴───────────────────────────────────────┘
```

---

## 🐳 Local Development Setup

### Prerequisites

- Docker & Docker Compose
- Python 3.11+
- Node.js 18+

### 1. Clone

```bash
git clone https://github.com/your-org/astraos.git
cd astraos
```

### 2. Environment

```bash
cp .env.example .env
# Edit .env with your values
```

### 3. Start PostgreSQL

```bash
docker-compose up -d
```

### 4. Backend

```bash
cd backend
pip install -e ".[dev]"
alembic upgrade head          # Run DB migrations
uvicorn app.main:app --reload # Start FastAPI
```

### 5. Frontend

```bash
cd frontend
npm install
npm run dev                   # Start React dev server
```

### 6. Access

| Service | URL |
|---|---|
| GCS Frontend | http://localhost:5173 |
| FastAPI Backend | http://localhost:8000 |
| API Docs (Swagger) | http://localhost:8000/docs |
| PostgreSQL | localhost:5432 |

---

## 🧪 Running Tests

### Backend
```bash
cd backend
pytest tests/ -v
```

### Frontend
```bash
cd frontend
npm run test
```

---

## 📋 Build Phases

| Phase | Description | Status |
|---|---|---|
| Phase 1 | Foundation: FastAPI + PostgreSQL + SQLAlchemy + Alembic | 🔨 In Progress |
| Phase 2 | Authentication: JWT + roles | ⬜ Planned |
| Phase 3 | Vehicle Management: full CRUD + API | ⬜ Planned |
| Phase 4 | Mission Planning: waypoints + assignment | ⬜ Planned |
| Phase 5 | Fleet Management | ⬜ Planned |
| Phase 6 | Live Map (Leaflet/MapboxGL) | ⬜ Planned |
| Phase 7 | Real-time telemetry via WebSocket | ⬜ Planned |
| Phase 8 | Alerts + Audit Log | ⬜ Planned |

---

## 🗺️ Roadmap Beyond V1

| Version | Focus |
|---|---|
| **V1** | Software platform — this repo |
| **V2** | ROS 2 + Zenoh integration, real drone comms |
| **V3** | Multi-drone coordination, swarm missions |
| **V4** | Edge compute, onboard AstraOS Core node |
| **V5** | Full autonomy stack |

---

## 🤝 Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md) for branching strategy and coding standards.

---

## 📄 License

Apache 2.0 — see [LICENSE](./LICENSE)

