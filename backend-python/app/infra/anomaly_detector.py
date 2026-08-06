import numpy as np
from sklearn.ensemble import IsolationForest

class DetectorAnomalias:
    def __init__(self, taxa_contaminacao: float = 0.01):
        """
        taxa_contaminacao: Percentagem de ruído tolerado no período de calibração.
        """
        self.modelo = IsolationForest(contamination=taxa_contaminacao, random_state=42)
        self.modelo_treinado = False

    def treinar_modelo(self, dados_historicos: list[float]):
        """
        Treina a IA para entender a 'bolha de normalidade' deste setup.
        """
        if not dados_historicos:
            return

        # O scikit-learn requer formato 2D
        dados_formatados = np.array(dados_historicos).reshape(-1, 1)

        # A IA estuda os dados
        self.modelo.fit(dados_formatados)
        self.modelo_treinado = True

    def verificar_anomalia(self, novo_valor: float) -> bool:
        """
        Avalia um dado em tempo real. Retorna True se for Anomalia, False se for Normal.
        """
        if not self.modelo_treinado:
            return False
        
        dado_novo_formatado = np.array([[novo_valor]])
        
        # predict retorna 1 para Normal (Inlier) e -1 para Anomalia (Outlier)
        resultado = self.modelo.predict(dado_novo_formatado)
        
        if resultado[0] == -1:
            return True
        else:
            return False