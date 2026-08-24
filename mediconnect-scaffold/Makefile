.PHONY: dev backend frontend seed train

dev:
	docker-compose up --build

backend:
	cd backend && uvicorn app.main:app --reload

frontend:
	cd frontend && npm run dev

seed:
	python scripts/generate_synthetic_data.py && python scripts/seed_database.py

train:
	python scripts/train_model.py
