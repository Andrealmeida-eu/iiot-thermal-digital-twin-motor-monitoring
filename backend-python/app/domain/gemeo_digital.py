
import time

class GemeoDigitalI2t:
    def __init__(self, corrente_referencia: float, constante_termica_seg: int):

        self.I_ref = corrente_referencia # Corrente nominal de referência do equipamento
        self.tau = constante_termica_seg # Constante de tempo térmica em segundos
        self.i2t_acumulado = 0.0 # Valor acumulado de I²t (estado interno)
        self.ultimo_tempo = time.time() # Registra o instante da última atualização

    def atualizar_i2t(self, corrente_medida: float) -> float:

        tempo_agora = time.time() # Captura o instante atual
        dt = tempo_agora - self.ultimo_tempo # Calcula o tempo decorrido desde a última atualização

        self.ultimo_tempo = tempo_agora # Atualiza o instante da última leitura

        # Limita o intervalo para evitar saltos excessivos se houver atraso
        if dt > 5.0:
            dt = 5.0

        relacao_aquecimento = (corrente_medida / self.I_ref) ** 2


        self.i2t_acumulado += (
                        relacao_aquecimento - self.i2t_acumulado
                              ) * (dt / self.tau)   # Atualiza o acumulador usando modelo exponencial de primeira ordem

        self.i2t_acumulado = max(0.0, self.i2t_acumulado) # Garante que o valor acumulado não fique negativo


        return self.i2t_acumulado * 100         # Retorna o valor em porcentagem