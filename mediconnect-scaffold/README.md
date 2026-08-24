# MediConnect

Predictive Healthcare Capacity Intelligence Platform — built for Smart India Hackathon (SIH).

Predicts healthcare capacity shortages before they occur and recommends preventive resource-allocation actions to hospitals and government health authorities.

## Structure
- `frontend/` — React + TypeScript dashboard
- `backend/` — FastAPI service (forecasts, capacity, readiness, recommendations, simulation)
- `ml/` — forecasting models, evaluation, explainability
- `data/` — schemas + synthetic/sample datasets
- `simulation/` — scenario definitions (heatwave, outbreak, accident surge, mass event)
- `iot/` — simulated telemetry
- `docs/` — architecture, product, research, SIH submission docs

See `docs/PROJECT_STATE.md` for current build status.

## Local setup
See `frontend/README` and `backend/README` (TODO) once each service has its own setup steps.
