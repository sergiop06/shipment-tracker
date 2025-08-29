from aiokafka import AIOKafkaProducer
import json
from datetime import datetime
from app.config import KAFKA_BOOTSTRAP_SERVERS

producer = None

async def init_kafka():
    global producer
    producer = AIOKafkaProducer(bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS)
    await producer.start()

async def send_event(event: dict):
    envelope = {
        "event_type": "shipment.status",
        "shipment": event,
        "received_at": datetime.utcnow().isoformat()
    }
    await producer.send_and_wait("shipments.events", json.dumps(envelope).encode("utf-8"))
