
# AstraOS V1 — New Team Member Onboarding Guide

Welcome to AstraOS. This guide tells you exactly what to do on day one.

---

## Step 1 — Clone the Repository

```bash
git clone https://github.com/your-org/astraos.git
cd astraos
```

---

## Step 2 — Set Up Environment Variables

```bash
cp .env.example .env
```

The defaults in `.env.example` work for local development.
**You don't need to change anything to get started.**

---

## Step 3 — Start the Database

```bash
docker-compose up -d
```

This starts PostgreSQL in Docker on port 5432.
Wait 5 seconds for it to be ready.

Verify:
```bash
docker-compose ps
# Should show: astraos_db   Up (healthy)
```

---

## Step 4 — Set Up the Backend

```bash
cd backend
pip install -e ".[dev]"      # installs all dependencies
alembic upgrade head          # creates all database tables
python scripts/seed_db.py     # loads test data
uvicorn app.main:app --reload # starts the API
```

Test it:
```
http://localhost:8000/docs    → Swagger UI (interactive API docs)
http://localhost:8000/api/v1/dashboard/summary  → JSON response
```

---

## Step 5 — Set Up the Frontend

```bash
cd frontend
npm install
npm run dev
```

Open:
```
http://localhost:5173
```

Log in with:
```
Email:    admin@astraos.dev
Password: AstraAdmin2025!
```

---

## Step 6 — Understand the Codebase

Read these files in this order:

1. `README.md` — What is AstraOS V1?
2. `docs/architecture/ARCHITECTURE.md` — How does it work?
3. `backend/app/main.py` — Where does the backend start?
4. `backend/app/models/vehicle.py` — What does a vehicle look like?
5. `backend/app/api/v1/vehicles.py` — How does the vehicle API work?
6. `backend/app/services/vehicle_service.py` — What are the business rules?
7. `backend/app/repositories/vehicle_repository.py` — How does it talk to the DB?
8. `frontend/src/types/index.ts` — What TypeScript types do we use?
9. `frontend/src/services/api.ts` — How does the frontend call the backend?

---

## Step 7 — Run the Tests

```bash
# Backend tests
cd backend
pytest tests/ -v

# Frontend tests
cd frontend
npm run test
```

All tests should pass on a fresh checkout.

---

## Common Questions

**Q: Where do I add a new API endpoint?**

1. Add the route in `backend/app/api/v1/<resource>.py`
2. Add the business logic in `backend/app/services/<resource>_service.py`
3. Add the DB query in `backend/app/repositories/<resource>_repository.py`
4. Add/update the schema in `backend/app/schemas/<resource>.py`
5. Add a test in `backend/tests/test_<resource>.py`

**Q: Where do I add a new frontend page?**

1. Create the page component in `frontend/src/pages/<PageName>/index.tsx`
2. Add the route in `frontend/src/app/router.tsx`
3. Add a link in `frontend/src/components/Sidebar/index.tsx`

**Q: How do I create a new DB migration?**

```bash
cd backend
alembic revision --autogenerate -m "describe what changed"
alembic upgrade head
```

**Q: How does real-time telemetry work?**

The `scripts/simulator.py` generates fake GPS data every 2 seconds
and broadcasts it via WebSocket to all connected frontend clients.
In V2, this is replaced by real drone telemetry. The frontend doesn't change.

**Q: What roles exist?**

| Role | Can do |
|---|---|
| ADMIN | Everything |
| OPERATOR | Create missions, acknowledge alerts |
| VIEWER | Read-only |

---

## Getting Help

- Architecture questions → `docs/architecture/ARCHITECTURE.md`
- API reference → `http://localhost:8000/docs` (Swagger)
- Codebase structure → `README.md`

