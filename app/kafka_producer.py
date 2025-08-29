from aiokafka import AIOKafkaProducer
from app.config import KAFKA_BOOTSTRAP_SERVERS, KAFKA_TOPIC
import json

producer = AIOKafkaProducer(
    bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

async def send_event(event: dict):
    await producer.send_and_wait(KAFKA_TOPIC, event)
