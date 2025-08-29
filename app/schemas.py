from pydantic import BaseModel, Field, field_validator
from datetime import datetime

ALLOWED_STATUSES = {"PICKED_UP", "IN_TRANSIT", "DELAYED", "DELIVERED"}

class ShipmentEvent(BaseModel):
    shipment_id: str
    status: str
    timestamp: datetime

    @field_validator("status")
    @classmethod
    def validate_status(cls, v):
        if v not in ALLOWED_STATUSES:
            raise ValueError(f"Invalid status: {v}")
        return v

    @field_validator("timestamp")
    @classmethod
    def validate_timestamp(cls, v):
        now = datetime.utcnow()
        if abs((now - v).total_seconds()) > 86400:
            raise ValueError("Timestamp must be within ±24h of current time")
        return v
