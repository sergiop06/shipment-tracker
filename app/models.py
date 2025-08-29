from sqlalchemy import Column, String, DateTime
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class ShipmentEventModel(Base):
    __tablename__ = "shipment_events"

    shipment_id = Column(String, primary_key=True)
    status = Column(String)
    timestamp = Column(DateTime)
