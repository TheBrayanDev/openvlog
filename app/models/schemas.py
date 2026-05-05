from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field
from datetime import date, datetime
from enum import Enum


class RecordType(str, Enum):
    TAX = "Tax"
    TRANSIT_RIGHTS = "Transit Rights"
    SOAT = "SOAT"
    RTM = "RTM"
    MAINTENANCE = "Maintenance"


# Base schemas
class VehicleRecordBase(BaseModel):
    plate: str = Field(..., description="Vehicle license plate")
    record_type: RecordType = Field(..., description="Type of record")


# Legal/Tax Payment Schema
class LegalPaymentCreate(VehicleRecordBase):
    amount: float = Field(..., description="Payment amount")
    limit_date: date = Field(..., description="Limit date to pay without sanctions")
    discount_percent: Optional[float] = Field(0, description="Manual discount percentage")
    discount_limit_date: Optional[date] = Field(None, description="Date until discount is valid")


# Maintenance Schema
class MaintenanceCreate(VehicleRecordBase):
    maintenance_details: str = Field(..., description="Precise work done description")
    total_cost: float = Field(..., description="Total maintenance cost")
    performed_date: date = Field(..., description="Date when maintenance was performed")


# Combined create schema
class VehicleRecordCreate(BaseModel):
    plate: str = Field(..., description="Vehicle license plate")
    record_type: RecordType = Field(..., description="Type of record")
    # Legal payment fields
    amount: Optional[float] = Field(None, description="Payment amount")
    limit_date: Optional[date] = Field(None, description="Limit date to pay")
    discount_percent: Optional[float] = Field(0, description="Manual discount percentage")
    discount_limit_date: Optional[date] = Field(None, description="Discount validity date")
    # Maintenance fields
    maintenance_details: Optional[str] = Field(None, description="Work done description")
    total_cost: Optional[float] = Field(None, description="Total maintenance cost")
    performed_date: Optional[date] = Field(None, description="Date performed")


class VehicleRecordResponse(BaseModel):
    id: int
    plate: str
    record_type: RecordType
    date_logged: date
    is_paid: bool
    # Legal/Tax fields
    amount: Optional[float] = None
    limit_date: Optional[date] = None
    discount_percent: Optional[float] = 0
    discount_limit_date: Optional[date] = None
    # Maintenance fields
    maintenance_details: Optional[str] = None
    total_cost: Optional[float] = None
    performed_date: Optional[date] = None
    # Calculated fields
    status: str
    final_price: Optional[float] = None

    class Config:
        from_attributes = True


class PaymentUpdate(BaseModel):
    is_paid: bool = True
