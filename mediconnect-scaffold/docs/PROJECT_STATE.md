# Project State

## Current Phase
Phase 1 — Foundation. Goal met: app runs end-to-end (backend + DB + frontend talking to each other, real data flowing through, no forecasting yet).

## Completed
- Repository structure
- SQLAlchemy models: Region, Hospital (backend/app/models/models.py)
- SQLite by default (DATABASE_URL env var switches to Postgres, docker-compose.yml has a Postgres service ready)
- Working endpoints: GET /health, GET /regions/, GET /regions/{id}, GET /hospitals/, GET /hospitals/?region_id=..., GET /hospitals/{id}
- scripts/generate_synthetic_data.py — writes ml/data/synthetic/regions.csv + hospitals.csv (4 regions, ~13 hospitals)
- scripts/seed_database.py — loads those CSVs into the DB
- Frontend Dashboard (frontend/src/pages/Dashboard.tsx) — fetches regions + hospitals from the API, renders per-region hospital cards with bed/ICU utilization %, ventilators, oxygen, ambulances. Labeled "prototype — synthetic data, no forecasting yet."
- Verified: backend serves real seeded data via curl; frontend type-checks and builds clean with `tsc --noEmit` + `vite build`

## In Progress
- Nothing predictive yet — current Dashboard shows live snapshot only, no forecast horizon, no PHCI, no risk trajectory

## Known Bugs
- None currently. (Earlier bug fixed: seed script and server were resolving the SQLite file relative to different working directories — database.py now resolves the path relative to backend/ regardless of where you run things from.)

## Next Task
Phase 2/3: build the forecasting baseline (moving average / linear regression) on top of the hospital data, expose it via a /forecasts endpoint, and add a forecast horizon selector to the dashboard. This is the first step toward PHCI.

## Files Changed
- backend/app/db/database.py, backend/app/models/models.py, backend/app/schemas/schemas.py
- backend/app/api/routes/{health,regions,hospitals}.py, backend/app/main.py
- scripts/generate_synthetic_data.py, scripts/seed_database.py
- frontend/{package.json,vite.config.ts,index.html,tsconfig.json}
- frontend/src/{main.tsx,index.css,App.tsx}
- frontend/src/{types/index.ts,api/client.ts,pages/Dashboard.tsx}

## Database Changes
- Added tables: regions, hospitals (see backend/app/models/models.py for schema)

## API Changes
- Added: GET /health, GET /regions/, GET /regions/{id}, GET /hospitals/, GET /hospitals/{id}

## ML Changes
- None yet (Phase 1 is pre-ML)

## Environment Variables
- DATABASE_URL (optional, defaults to local SQLite) — see .env.example
- VITE_API_BASE_URL (frontend, defaults to http://localhost:8000) — see frontend/.env.example

## Commands
```
# Backend
cd backend
pip install -r requirements.txt
cd ..
python scripts/generate_synthetic_data.py
python scripts/seed_database.py
cd backend
uvicorn app.main:app --reload

# Frontend (separate terminal)
cd frontend
npm install
npm run dev
```

## Important Decisions
- MVP does not depend on live hospital API integration (synthetic + public data first)
- Baseline forecasting models before anything deep-learning
- Dropped the citizen-facing booking/telemedicine/pharmacy/lab-test UI (from an earlier AI-Studio-generated draft) — kept only the visual language and the hospital-availability-card concept, folded into the Hospital Detail view. Rationale: those features need live hospital/pharmacy/lab integrations the spec explicitly avoids, and risked making the project look like "another Practo," undercutting the predictive-intelligence pitch.
- react-leaflet/recharts deliberately left out of frontend/package.json until Phase 8 (map/charts) — react-leaflet 4.x doesn't support React 19 yet; re-check versions before adding.

## Do Not Change
- The DATABASE_URL resolution logic in backend/app/db/database.py (resolves relative to backend/, not CWD) — changing this reintroduces the seed/server DB-mismatch bug.
