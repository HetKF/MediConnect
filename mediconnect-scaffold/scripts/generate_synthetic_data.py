"""
Generates synthetic regions + hospitals as CSVs in ml/data/synthetic/.

This is Tier 2 data (see docs/research/datasets.md) — clearly not real,
used to make the app runnable and demoable without hospital integration.
Run: python scripts/generate_synthetic_data.py
"""
import csv
import os
import random

random.seed(42)

OUT_DIR = os.path.join("ml", "data", "synthetic")
os.makedirs(OUT_DIR, exist_ok=True)

REGIONS = [
    {"id": "reg_pune_central", "name": "Pune Central", "state": "Maharashtra", "population": 850000},
    {"id": "reg_pune_east", "name": "Pune East", "state": "Maharashtra", "population": 620000},
    {"id": "reg_mumbai_south", "name": "Mumbai South", "state": "Maharashtra", "population": 1100000},
    {"id": "reg_nagpur", "name": "Nagpur", "state": "Maharashtra", "population": 540000},
]

HOSPITAL_NAMES = [
    "City General Hospital", "St. Mary's Medical Center", "Sanjeevani Hospital",
    "Government Civil Hospital", "Lifeline Multispecialty Hospital",
]


def generate_hospitals():
    hospitals = []
    for region in REGIONS:
        n = random.randint(2, 4)
        for i in range(n):
            total_beds = random.randint(80, 300)
            occupied_beds = random.randint(int(total_beds * 0.4), int(total_beds * 0.95))
            icu_beds = random.randint(10, 40)
            icu_occupied = random.randint(int(icu_beds * 0.3), icu_beds)
            vents_total = random.randint(5, 20)
            vents_available = random.randint(0, vents_total)

            hospitals.append({
                "id": f"{region['id']}_h{i+1}",
                "name": f"{HOSPITAL_NAMES[i % len(HOSPITAL_NAMES)]} - {region['name']}",
                "region_id": region["id"],
                "total_beds": total_beds,
                "occupied_beds": occupied_beds,
                "icu_beds": icu_beds,
                "icu_occupied": icu_occupied,
                "ventilators_total": vents_total,
                "ventilators_available": vents_available,
                "oxygen_level_pct": round(random.uniform(55, 99), 1),
                "staff_available_pct": round(random.uniform(60, 100), 1),
                "ambulances_available": random.randint(0, 8),
            })
    return hospitals


def write_csv(path, rows, fieldnames):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    write_csv(
        os.path.join(OUT_DIR, "regions.csv"),
        REGIONS,
        fieldnames=["id", "name", "state", "population"],
    )
    hospitals = generate_hospitals()
    write_csv(
        os.path.join(OUT_DIR, "hospitals.csv"),
        hospitals,
        fieldnames=[
            "id", "name", "region_id", "total_beds", "occupied_beds",
            "icu_beds", "icu_occupied", "ventilators_total", "ventilators_available",
            "oxygen_level_pct", "staff_available_pct", "ambulances_available",
        ],
    )
    print(f"Generated {len(REGIONS)} regions and {len(hospitals)} hospitals -> {OUT_DIR}")
