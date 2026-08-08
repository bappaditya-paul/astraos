
# Contributing to AstraOS

## Branch Strategy

```
main          → stable, always deployable
develop       → integration branch, merges into main
feature/*     → one branch per feature/phase
hotfix/*      → urgent fixes to main
```

## Workflow

```bash
git checkout develop
git pull
git checkout -b feature/phase-3-vehicles
# ... make your changes ...
git commit -m "feat(vehicles): add vehicle CRUD API"
git push origin feature/phase-3-vehicles
# Open a Pull Request → develop
```

## Commit Format

```
<type>(<scope>): <message>

Types: feat | fix | docs | test | refactor | chore
Scope: auth | vehicles | missions | fleets | alerts | frontend | db | docs
```

Examples:
```
feat(vehicles): add vehicle CRUD endpoints
fix(auth): handle expired token gracefully
docs(architecture): update WebSocket flow diagram
test(missions): add abort mission test case
```

## Code Standards

- Backend: follow PEP 8, use type hints on all functions
- Frontend: strict TypeScript (no `any`), functional components only
- All new features need tests before merge
- All PRs need at least one review before merge

## Phase Ownership

| Phase | Description | Owner |
|---|---|---|
| Phase 1 | Foundation: FastAPI + PostgreSQL + Alembic + Health + Settings | Backend Team |
| Phase 2 | Authentication: JWT + roles | Backend Team |
| Phase 3 | Vehicle Management: CRUD + Capabilities + Adapter Interface | Full Stack |
| Phase 4 | Mission Planning: waypoints + assignment + progress tracking | Full Stack |
| Phase 5 | Fleet Management | Full Stack |
| Phase 6 | Live Map (Leaflet) | Frontend Team |
| Phase 7 | Real-time: Telemetry Service + WebSocket + History | Backend + Frontend |
| Phase 8 | Alerts + Audit Log | Backend Team |

