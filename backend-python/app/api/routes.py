from fastapi import APIRouter

router = APIRouter()

@router.get("/status", tags=["Monitoramento"])
def get_status():
    """Endpoint para health check do container."""
    return {
        "status": "online",
        "message": "Serviço escutando MQTT e persistindo no InfluxDB. Arquitetura Desacoplada."
    }


