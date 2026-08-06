from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.core.config import settings
from app.infra.database import InfluxRepository
from app.infra.mqtt import MQTTManager
from app.services.data_handler import DataProcessor

# ----------------------------------------------
# Injeção de Dependências (Composition Root) ---
#-----------------------------------------------


db_repo = InfluxRepository(
    url=settings.INFLUX_URL,
    token=settings.INFLUX_TOKEN,
    org=settings.INFLUX_ORG,
    bucket=settings.INFLUX_BUCKET
)

processor = DataProcessor(db_repository=db_repo)

mqtt_manager = MQTTManager(
    broker=settings.MQTT_BROKER,
    port=settings.MQTT_PORT,
    topic=settings.MQTT_TOPIC,
    processor=processor
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    mqtt_manager.start()
    yield
    # Shutdown
    mqtt_manager.stop()
    db_repo.close()