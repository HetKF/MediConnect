from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db.database import Base, engine
from app.models import models  # noqa: F401 (registers models on Base before create_all)
from app.api.routes import health, regions, hospitals

Base.metadata.create_all(bind=engine)

app = FastAPI(title="MediConnect API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(regions.router)
app.include_router(hospitals.router)
