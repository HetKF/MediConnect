from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.models import Region
from app.schemas.schemas import RegionOut

router = APIRouter(prefix="/regions", tags=["regions"])


@router.get("/", response_model=List[RegionOut])
def list_regions(db: Session = Depends(get_db)):
    return db.query(Region).all()


@router.get("/{region_id}", response_model=RegionOut)
def get_region(region_id: str, db: Session = Depends(get_db)):
    return db.query(Region).filter(Region.id == region_id).first()
