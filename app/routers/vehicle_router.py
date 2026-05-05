from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from app.security.api_key import require_api_key
from app.models.schemas import VehicleRecordCreate, VehicleRecordResponse
from app.services.service import VehicleService
from app.models.database import get_db

router = APIRouter(dependencies=[Depends(require_api_key)])


@router.get("/", response_model=List[VehicleRecordResponse])
async def list_records(plate: Optional[str] = None, db: Session = Depends(get_db)):
    return VehicleService.get_all_records(db, plate)


@router.get("/{record_id}", response_model=VehicleRecordResponse)
async def get_record(record_id: int, db: Session = Depends(get_db)):
    return VehicleService.get_record(db, record_id)


@router.post("/", response_model=VehicleRecordResponse, status_code=status.HTTP_201_CREATED)
async def create_record(payload: VehicleRecordCreate, db: Session = Depends(get_db)):
    return VehicleService.create_record(db, payload)


@router.patch("/{record_id}/pay", response_model=VehicleRecordResponse)
async def mark_paid(record_id: int, db: Session = Depends(get_db)):
    return VehicleService.mark_paid(db, record_id)


@router.delete("/{record_id}")
async def delete_record(record_id: int, db: Session = Depends(get_db)):
    return VehicleService.delete_record(db, record_id)
