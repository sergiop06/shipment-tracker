from aiokafka import AIOKafkaConsumer
import asyncio
import json
from app.config import KAFKA_BOOTSTRAP_SERVERS, KAFKA_TOPIC

async def consume():
    consumer = AIOKafkaConsumer(
        KAFKA_TOPIC,
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        group_id="shipment-consumer",
        auto_offset_reset="earliest",
        value_deserializer=lambda m: json.loads(m.decode("utf-8"))
    )
    await consumer.start()
    try:
        async for msg in consumer:
            print(f"Consumed: {msg.value}")
            # TODO: persist to DB
    finally:
        await consumer.stop()

if __name__ == "__main__":
    asyncio.run(consume())
