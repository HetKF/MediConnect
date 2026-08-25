"""
Database engine + session setup.

Defaults to a local SQLite file so the app runs with zero setup.
Set DATABASE_URL in .env to point at Postgres (see docker-compose.yml)
when you're ready to switch — nothing else in the code needs to change.
"""
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Resolve the SQLite file relative to backend/ (this file's grandparent dir),
# not the current working directory — so it's the same DB file no matter
# where you run uvicorn or the seed script from.
_BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_DEFAULT_SQLITE_PATH = os.path.join(_BACKEND_DIR, "mediconnect.db")

DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{_DEFAULT_SQLITE_PATH}")

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
