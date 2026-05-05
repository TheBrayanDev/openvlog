from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from datetime import date
from app.models.vehicle import VehicleRecord
from app.models.schemas import VehicleRecordCreate, VehicleRecordResponse, RecordType
from app.services.status_service import StatusService


class VehicleService:
    @staticmethod
    def get_all_records(db: Session, plate: str = None):
        query = db.query(VehicleRecord)
        if plate:
            query = query.filter(VehicleRecord.plate == plate)
        records = query.all()
        return [VehicleService._build_response(r) for r in records]

    @staticmethod
    def get_record(db: Session, record_id: int):
        record = db.query(VehicleRecord).filter(VehicleRecord.id == record_id).first()
        if not record:
            raise HTTPException(status_code=404, detail="Record not found")
        return VehicleService._build_response(record)

    @staticmethod
    def create_record(db: Session, record: VehicleRecordCreate):
        today = date(2026, 5, 4)
        data = record.model_dump()

        db_record = VehicleRecord(
            plate=data["plate"],
            record_type=data["record_type"],
            is_paid=False,
            date_logged=today,
        )

        if data["record_type"] in [RecordType.TAX, RecordType.TRANSIT_RIGHTS, RecordType.SOAT, RecordType.RTM]:
            db_record.amount = data.get("amount")
            db_record.limit_date = data.get("limit_date")
            db_record.discount_percent = data.get("discount_percent", 0)
            db_record.discount_limit_date = data.get("discount_limit_date")

        if data["record_type"] == RecordType.MAINTENANCE:
            db_record.maintenance_details = data.get("maintenance_details")
            db_record.total_cost = data.get("total_cost")
            db_record.performed_date = data.get("performed_date")

        db.add(db_record)
        db.commit()
        db.refresh(db_record)
        return VehicleService._build_response(db_record)

    @staticmethod
    def mark_paid(db: Session, record_id: int):
        record = db.query(VehicleRecord).filter(VehicleRecord.id == record_id).first()
        if not record:
            raise HTTPException(status_code=404, detail="Record not found")
        record.is_paid = True
        db.commit()
        db.refresh(record)
        return VehicleService._build_response(record)

    @staticmethod
    def delete_record(db: Session, record_id: int):
        record = db.query(VehicleRecord).filter(VehicleRecord.id == record_id).first()
        if not record:
            raise HTTPException(status_code=404, detail="Record not found")
        db.delete(record)
        db.commit()
        return {"message": "Record deleted"}

    @staticmethod
    def _build_response(record: VehicleRecord) -> VehicleRecordResponse:
        status = StatusService.calculate_status(record.limit_date, record.is_paid) if record.limit_date else "Completed"

        final_price = None
        if record.amount and record.amount > 0:
            if record.discount_percent and record.discount_limit_date:
                final_price = StatusService.calculate_final_price(
                    record.amount, record.discount_percent, record.discount_limit_date
                )
            else:
                final_price = record.amount

        return VehicleRecordResponse(
            id=record.id,
            plate=record.plate,
            record_type=record.record_type,
            date_logged=record.date_logged,
            is_paid=record.is_paid,
            amount=record.amount,
            limit_date=record.limit_date,
            discount_percent=record.discount_percent,
            discount_limit_date=record.discount_limit_date,
            maintenance_details=record.maintenance_details,
            total_cost=record.total_cost,
            performed_date=record.performed_date,
            status=status,
            final_price=final_price,
        )
