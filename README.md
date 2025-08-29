📦 Shipment Tracker Microservice

Event-driven shipment tracking system built with FastAPI, Kafka, PostgreSQL, and Docker Compose. Designed for hackathon-grade demos, reproducibility, and modular deployment.
🚀 Features

    REST API for creating shipment events

    Kafka producer/consumer pipeline

    PostgreSQL persistence layer

    Async architecture with SQLAlchemy + asyncpg

    .env.sample for portable config

    Docker-ready structure

🧱 Tech Stack
Layer	Tool/Lib
API	FastAPI
Messaging	Kafka (via aiokafka)
DB	PostgreSQL + asyncpg
ORM	SQLAlchemy (async)
Config	python-dotenv
Runtime	Uvicorn
Container	Docker Compose
📁 Project Structure
Code