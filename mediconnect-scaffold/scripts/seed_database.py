"""
Loads the synthetic CSVs (ml/data/synthetic/) into the database.
Run generate_synthetic_data.py first.
Run: python scripts/seed_database.py
"""
import csv
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))

from app.db.database import Base, engine, SessionLocal
from app.models.models import Region, Hospital

SYNTHETIC_DIR = os.path.join("ml", "data", "synthetic")


def load_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    db.query(Hospital).delete()
    db.query(Region).delete()

    regions = load_csv(os.path.join(SYNTHETIC_DIR, "regions.csv"))
    for r in regions:
        db.add(Region(id=r["id"], name=r["name"], state=r["state"], population=int(r["population"])))

    hospitals = load_csv(os.path.join(SYNTHETIC_DIR, "hospitals.csv"))
    for h in hospitals:
        db.add(Hospital(
            id=h["id"], name=h["name"], region_id=h["region_id"],
            total_beds=int(h["total_beds"]), occupied_beds=int(h["occupied_beds"]),
            icu_beds=int(h["icu_beds"]), icu_occupied=int(h["icu_occupied"]),
            ventilators_total=int(h["ventilators_total"]), ventilators_available=int(h["ventilators_available"]),
            oxygen_level_pct=float(h["oxygen_level_pct"]), staff_available_pct=float(h["staff_available_pct"]),
            ambulances_available=int(h["ambulances_available"]),
        ))

    db.commit()
    db.close()
    print(f"Seeded {len(regions)} regions and {len(hospitals)} hospitals")


if __name__ == "__main__":
    seed()
