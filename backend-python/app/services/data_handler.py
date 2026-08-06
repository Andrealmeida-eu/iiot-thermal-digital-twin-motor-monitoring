import json
import time
from datetime import datetime
from zoneinfo import ZoneInfo
from pydantic import ValidationError
from app.infra.database import InfluxRepository
from pydantic import ValidationError
from app.domain.data_entry_model import MachineData
from app.domain.gemeo_digital import GemeoDigitalI2t
from app.infra.anomaly_detector import DetectorAnomalias


CATALOGO_MOTORES: dict = {
    "gira_tubo": {"I_ref": 2.7, "tau": 600},
    "feeder": {"I_ref": 11.7, "tau": 1800},
    "tesoura": {"I_ref": 11.7, "tau": 1800},
    "distribuidor": {"I_ref": 11.7, "tau": 1800},
    "t1": {"I_ref": 11.7, "tau": 1800},
    "roda": {"I_ref": 11.7, "tau": 1800},
    "t2": {"I_ref": 11.7, "tau": 1800},
    "DEFAULT": {"I_ref": 3.5, "tau": 1800}
}

sp_tz = ZoneInfo("America/Sao_Paulo")

class DataProcessor:
    """
    Regra de negócio pura. 
    Recebe do MQTT, valida com o Domain, envia para a Infrastructure.
    """
    def __init__(self, db_repository: InfluxRepository):
        self.db = db_repository
        self.frota_motores = {}
        
        # Inicializa a IA exclusiva para a temperatura do CCM
        self.ia_ccm = DetectorAnomalias(taxa_contaminacao=0.05)
        self.dados_treino_ccm = []
        self.estado_ccm = "CALIBRANDO"

    def process_raw_data(self, payload: str, topico: str):
        try:
            # 1. Desserializa
            data_dict = json.loads(payload)
            machine = topico.split("/")
            
            machine_name = machine[2]
            timestamp = datetime.now(sp_tz).isoformat()

            finally_data = {
                "maquina": machine_name,
                "timestamp": timestamp,
                "leituras": data_dict
            }
            # 2. Valida via Domain Model
            machine_data = MachineData(**finally_data)

            dados_enriquecidos = {}

            # ----------------------------------------------
            # LOOP ÚNICO PARA TODAS AS LEITURAS
            # ----------------------------------------------
            for chave, valor in machine_data.leituras.items():
                # Guarda o dado original (seja motor ou temperatura)
                dados_enriquecidos[chave] = valor

                # --------------------------------------------------
                # CAMINHO 1: É A TEMPERATURA DO CCM?
                # --------------------------------------------------
                if chave == "temperatura_ccm":
                    if self.estado_ccm == "CALIBRANDO":
                        self.dados_treino_ccm.append(valor)
                        dados_enriquecidos["temperatura_ccm_ALERTA"] = 0

                        if len(self.dados_treino_ccm) >= 7200:
                            print("✅ Calibração da IA do Painel CCM concluída!")
                            self.ia_ccm.treinar_modelo(self.dados_treino_ccm)
                            self.estado_ccm = "MONITORANDO"
                            
                    elif self.estado_ccm == "MONITORANDO":
                        e_anomalia_ccm = self.ia_ccm.verificar_anomalia(valor)
                        dados_enriquecidos["temperatura_ccm_ALERTA"] = 1 if e_anomalia_ccm else 0
                        
                        if e_anomalia_ccm:
                            print(f"🔥 ALARME CCM: Temperatura atípica detetada ({valor}°C)!")

                    continue # PULA PARA A PRÓXIMA LEITURA


                # --------------------------------------------------
                # CAMINHO 2: SE CHEGOU AQUI, É UM MOTOR!
                # --------------------------------------------------

                nome_motor = chave
                valor_corrente = valor
                unique_key = f"{machine_data.maquina}_{nome_motor}"

                # Cria o estado do motor se for a primeira vez
                if unique_key not in self.frota_motores:
                    config = CATALOGO_MOTORES.get(nome_motor, CATALOGO_MOTORES["DEFAULT"])
                    self.frota_motores[unique_key] = {
                        "gemeo": GemeoDigitalI2t(config["I_ref"], config["tau"]),
                        "ia": DetectorAnomalias(taxa_contaminacao=0.01),
                        "estado": "CALIBRANDO",
                        "dados_treino": [],
                        "tempo_ultima_paragem": time.time()
                    }
                    print(f"🤖 Monitoramento Inteligente iniciado para o motor: {unique_key}")

                motor_info = self.frota_motores[unique_key]
                
                # O Gémeo Digital calcula a conversão física (I2T)
                i2t = motor_info["gemeo"].atualizar_i2t(valor_corrente)
                dados_enriquecidos[f"{nome_motor}_I2T"] = round(i2t, 3)

                # Máquina Parada
                if valor_corrente <= 0:
                    tempo_parado = time.time() - motor_info["tempo_ultima_paragem"]
                    if tempo_parado > 600 and motor_info["estado"] != "CALIBRANDO":
                        print(f"🔄 Setup longo detetado em {unique_key}. IA resetada para o próximo produto.")
                        motor_info["estado"] = "CALIBRANDO"
                        motor_info["dados_treino"] = []
                        motor_info["ia"].modelo_treinado = False


                        motor_info["gemeo"].i2t_acumulado = 0.0
                        
                    dados_enriquecidos[f"{nome_motor}_ALERTA"] = 0
                    continue # Fim do processamento para este motor

                # Máquina funcionando: atualiza o relógio
                motor_info["tempo_ultima_paragem"] = time.time()

                # IA dos Motores
                if motor_info["estado"] == "CALIBRANDO":
                    motor_info["dados_treino"].append(i2t)
                    dados_enriquecidos[f"{nome_motor}_ALERTA"] = 0

                    if len(motor_info["dados_treino"]) >= 1000:
                        print(f"✅ Calibração Auto-concluída para {unique_key}. Iniciando vigilância!")
                        motor_info["ia"].treinar_modelo(motor_info["dados_treino"])
                        motor_info["estado"] = "MONITORANDO"

                elif motor_info["estado"] == "MONITORANDO":
                    e_anomalia = motor_info["ia"].verificar_anomalia(i2t)
                    dados_enriquecidos[f"{nome_motor}_ALERTA"] = 1 if e_anomalia else 0


            # --------------------------------------------
            # PERSISTÊNCIA NO BANCO DE DADOS
            # --------------------------------------------
            self.db.save_measurement(
                maquina=machine_data.maquina,
                motores=dados_enriquecidos, # Passando o pacote completo
                timestamp=machine_data.timestamp
            )
            print(f"✅ [{machine_data.maquina}] Correntes persistidas com sucesso.")
            
        except ValidationError as e:
            print(f"⚠️ Formato de dados inválido: {e}")
        except json.JSONDecodeError:
            print(f"⚠️ Falha ao decodificar JSON: {payload}")
        except Exception as e:
            print(f"❌ Erro crítico no processamento: {e}")