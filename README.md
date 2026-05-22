# Intraday Taiwan Trading Dashboard

AI-ready monorepo for a Taiwan stock intraday trading dashboard with FastAPI backend rules, a thread-safe realtime pipeline, and a React TypeScript frontend.

Project requirements are maintained in `AI_DayTrading_Development_Context.md`.

## Backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
uvicorn app.main:app --reload
```

## Frontend

```bash
cd frontend
npm install
npm run dev
```

## Docker

Run the full project with Docker Compose:

```bash
docker compose up --build
```

Services:

- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- Backend health check: http://localhost:8000/health
- WebSocket endpoint: ws://localhost:8000/ws/ticks

The frontend container proxies `/api` and `/ws` to the backend container through the Compose network.

## Database

This initial implementation does not require a database. Market snapshots, positions, and review data are in-memory/sample service data so the dashboard and validation rules can run deterministically.

A database should be added before production use to persist:

- orders and executions
- open/closed positions
- market snapshots or tick history if retention is required
- daily review inputs/results
- audit records for validations and broker responses

PostgreSQL is the conservative default choice for the next phase. Avoid adding Redis/Kafka unless the realtime volume and multi-process requirements justify it.

The backend is authoritative for validation, positions, fees, taxes, order state, and PnL. The frontend performs client-side checks only to improve input ergonomics.
