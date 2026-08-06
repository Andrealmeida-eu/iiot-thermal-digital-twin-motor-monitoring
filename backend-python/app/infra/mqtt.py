import paho.mqtt.client as mqtt

class MQTTManager:
    """
    Gerencia a conexão com o broker e recebe o injetor de dependência (o processador).
    """
    def __init__(self, broker: str, port: int, topic: str, processor):
        self.broker = broker
        self.port = port
        self.topic = topic
        self.processor = processor  # Classe que vai tratar os dados recebidos
        
        self.client = mqtt.Client()
        self.client.on_connect = self._on_connect
        self.client.on_message = self._on_message

    def _on_connect(self, client, userdata, flags, rc):
        if rc == 0:
            print(f"🔥 MQTT Conectado. Escutando tópico: {self.topic}")
            self.client.subscribe(self.topic)
        else:
            print(f"❌ Falha MQTT. Código: {rc}")

    def _on_message(self, client, userdata, msg):

        print(f"MQTT: {msg.topic}")

        topico = msg.topic
        # Apenas pega a string bruta e passa para o serviço de negócio
        payload = msg.payload.decode()
        print(f"MQTT  ---> {payload}")
        self.processor.process_raw_data(payload, topico)

    def start(self):
        self.client.connect(self.broker, self.port, 60)
        self.client.loop_start()

    def stop(self):
        self.client.loop_stop()
        self.client.disconnect()