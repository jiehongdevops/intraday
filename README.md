# Intraday Taiwan Trading Dashboard

AI-ready monorepo for a Taiwan stock intraday trading dashboard with FastAPI backend rules, a thread-safe realtime pipeline, and a React TypeScript frontend.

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

The backend is authoritative for validation, positions, fees, taxes, order state, and PnL. The frontend performs client-side checks only to improve input ergonomics.

