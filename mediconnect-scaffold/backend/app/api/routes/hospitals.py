from typing import List, Optional
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.models import Hospital
from app.schemas.schemas import HospitalOut

router = APIRouter(prefix="/hospitals", tags=["hospitals"])


@router.get("/", response_model=List[HospitalOut])
def list_hospitals(region_id: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(Hospital)
    if region_id:
        query = query.filter(Hospital.region_id == region_id)
    return query.all()


@router.get("/{hospital_id}", response_model=HospitalOut)
def get_hospital(hospital_id: str, db: Session = Depends(get_db)):
    return db.query(Hospital).filter(Hospital.id == hospital_id).first()
