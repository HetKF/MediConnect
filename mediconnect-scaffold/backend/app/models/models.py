"""
ORM models — Phase 1 foundation only: Region + Hospital.

These map to the same shape as the synthetic dataset (see
scripts/generate_synthetic_data.py). Forecast/PHCI/readiness tables
get added in Phase 5/6 on top of this.
"""
from sqlalchemy import Column, Integer, String, Float
from app.db.database import Base


class Region(Base):
    __tablename__ = "regions"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    state = Column(String, nullable=False)
    population = Column(Integer, nullable=False)


class Hospital(Base):
    __tablename__ = "hospitals"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    region_id = Column(String, index=True, nullable=False)

    total_beds = Column(Integer, nullable=False)
    occupied_beds = Column(Integer, nullable=False)

    icu_beds = Column(Integer, nullable=False)
    icu_occupied = Column(Integer, nullable=False)

    ventilators_available = Column(Integer, nullable=False)
    ventilators_total = Column(Integer, nullable=False)

    oxygen_level_pct = Column(Float, nullable=False)
    staff_available_pct = Column(Float, nullable=False)
    ambulances_available = Column(Integer, nullable=False)
