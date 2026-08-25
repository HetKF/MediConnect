# MediConnect

Predictive Healthcare Capacity Intelligence Platform — built for Smart India Hackathon (SIH).

Predicts healthcare capacity shortages before they occur and recommends preventive resource-allocation actions to hospitals and government health authorities.

## Structure
- `frontend/` — React + TypeScript dashboard
- `backend/` — FastAPI service (forecasts, capacity, readiness, recommendations, simulation)
- `ml/` — forecasting models, evaluation, explainability
- `data/` — schemas + synthetic/sample datasets
- `simulation/` — scenario definitions (heatwave, outbreak, accident surge, mass event)
- `iot/` — telemetry schema + simulator (MediConnect only *consumes* sensor data, never deploys hardware — see iot/README.md)
- `docs/` — architecture, product, research, SIH submission docs

See `docs/PROJECT_STATE.md` for current build status.

## Running locally

**Backend + DB (SQLite by default, no setup needed):**
```
cd backend
pip install -r requirements.txt
cd ..
python scripts/generate_synthetic_data.py
python scripts/seed_database.py
cd backend
uvicorn app.main:app --reload
```
API runs at http://localhost:8000 — check http://localhost:8000/health

**Frontend (separate terminal):**
```
cd frontend
npm install
npm run dev
```
Runs at http://localhost:3000, fetching from the backend.

To switch the backend to Postgres later, set `DATABASE_URL` in `.env` (see `docker-compose.yml` for a ready-to-run Postgres service) — no code changes needed.
