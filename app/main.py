from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.routes import router
from app.kafka_producer import producer

@asynccontextmanager
async def lifespan(app: FastAPI):
    await producer.start()
    yield
    await producer.stop()

app = FastAPI(lifespan=lifespan)
app.include_router(router)
