from pydantic import BaseModel


class RegionOut(BaseModel):
    id: str
    name: str
    state: str
    population: int

    class Config:
        from_attributes = True


class HospitalOut(BaseModel):
    id: str
    name: str
    region_id: str
    total_beds: int
    occupied_beds: int
    icu_beds: int
    icu_occupied: int
    ventilators_available: int
    ventilators_total: int
    oxygen_level_pct: float
    staff_available_pct: float
    ambulances_available: int

    class Config:
        from_attributes = True
