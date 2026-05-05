from sqlalchemy import Column, Integer, String, Date, Boolean, Float, Text, Enum
from sqlalchemy.sql import func
from datetime import date
from app.models.database import Base
from app.models.schemas import RecordType


class VehicleRecord(Base):
    __tablename__ = "vehicle_records"

    id = Column(Integer, primary_key=True, index=True)
    plate = Column(String(10), nullable=False, index=True)
    record_type = Column(Enum(RecordType), nullable=False)

    date_logged = Column(Date, server_default=func.current_date())
    is_paid = Column(Boolean, default=False)

    # Legal/Tax fields
    amount = Column(Float, nullable=True)
    limit_date = Column(Date, nullable=True)
    discount_percent = Column(Float, default=0)
    discount_limit_date = Column(Date, nullable=True)

    # Maintenance fields
    maintenance_details = Column(Text, nullable=True)
    total_cost = Column(Float, nullable=True)
    performed_date = Column(Date, nullable=True)
