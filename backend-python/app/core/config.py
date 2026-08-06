from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """
    Mapeia automaticamente as variáveis do arquivo .env.
    Nenhum segredo fica hardcoded no código.
    """
    INFLUX_URL: str
    INFLUX_TOKEN: str
    INFLUX_ORG: str
    INFLUX_BUCKET: str
    
    MQTT_BROKER: str
    MQTT_PORT: int = 1883
    MQTT_TOPIC: str

    class Config:
        env_file = ".env"

# Instância única exportada para o resto da aplicação
settings = Settings()