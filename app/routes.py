from fastapi import APIRouter
from app.kafka_producer import send_event

router = APIRouter()

@router.post("/shipments")
async def create_shipment(data: dict):
    await send_event(data)
    return {"status": "event sent"}
