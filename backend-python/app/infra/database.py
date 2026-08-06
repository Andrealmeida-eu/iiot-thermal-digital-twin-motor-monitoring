from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS

class InfluxRepository:
    """
    Classe dedicada exclusivamente a conversar com o InfluxDB.
    Não sabe nada sobre MQTT ou FastAPI.
    """
    def __init__(self, url: str, token: str, org: str, bucket: str):
        self.bucket = bucket
        self.org = org
        self.client = InfluxDBClient(url=url, token=token, org=org)
        self.write_api = self.client.write_api(write_options=SYNCHRONOUS)

    def save_measurement(self, maquina: str, motores: dict, timestamp: str = None):
        ponto = Point("corrente_motores").tag("maquina", maquina)
        
        for motor, corrente in motores.items():
            ponto.field(motor, float(corrente))
            
        if timestamp:
            ponto.time(timestamp)

        self.write_api.write(bucket=self.bucket, org=self.org, record=ponto)

    def close(self):
        self.client.close()