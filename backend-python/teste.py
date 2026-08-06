import time
import random
from app.infra.anomaly_detector import DetectorAnomalias

def testar_maquinas_e_ias():
    print("="*60)
    print("🧪 INICIANDO TESTE DO ALGORITMO ISOLATION FOREST")
    print("="*60)

    # ---------------------------------------------------------
    # TESTE 1: A IA DOS MOTORES (I²T)
    # Cenário: Setup mudou para uma garrafa pesada. O normal agora é alto (55%).
    # ---------------------------------------------------------
    print("\n[TESTE 1] - MOTOR DA TESOURA (I²T)")
    ia_motor = DetectorAnomalias(taxa_contaminacao=0.01) # Tolerância de 1%
    
    # Simulando o período de Calibração (Gerando 1000 dados entre 54% e 56%)
    print("⏳ A simular período de calibração pós-setup (I²t entre 54% e 56%)...")
    dados_treino_motor = [random.uniform(54.0, 56.0) for _ in range(1000)]
    ia_motor.treinar_modelo(dados_treino_motor)
    
    # Testando o motor a rodar em tempo real
    testes_motor = [
        ("Corte Normal", 55.1),
        ("Corte Normal", 54.8),
        ("Atrito Leve (Falta graxa)", 60.5), # Deve ser Anomalia!
        ("Corte Normal", 55.9),
        ("Falha (Motor parou de fazer força)", 10.0) # Deve ser Anomalia!
    ]
    
    for descricao, valor in testes_motor:
        anomalia = ia_motor.verificar_anomalia(valor)
        icone = "🔴 ALARME" if anomalia else "🟢 OK"
        print(f"  -> {descricao}: Lendo {valor}% | Resultado: {icone}")
        time.sleep(0.5)


    # ---------------------------------------------------------
    # TESTE 2: A IA DO PAINEL CCM (TEMPERATURA)
    # Cenário: Fábrica em laboração. O ar-condicionado mantém entre 25°C e 28°C.
    # ---------------------------------------------------------
    print("\n" + "="*60)
    print("[TESTE 2] - PAINEL CCM (TEMPERATURA AMBIENTE)")
    print("="*60)
    
    ia_ccm = DetectorAnomalias(taxa_contaminacao=0.05) # Tolerância de 5% (ar muda devagar)
    
    # Simulando o período de Calibração longo (Gerando 7200 dados entre 25°C e 28°C)
    print("⏳ A simular calibração lenta do CCM (Ar-condicionado normal entre 25°C e 28°C)...")
    dados_treino_ccm = [random.uniform(25.0, 28.0) for _ in range(7200)]
    ia_ccm.treinar_modelo(dados_treino_ccm)
    
    # Testando a temperatura do CCM ao longo do mês
    testes_ccm = [
        ("Manhã Fria", 26.2),
        ("Tarde Quente (Mas AC aguenta)", 27.9),
        ("Filtro do AC começou a entupir", 32.5), # Deve ser Anomalia!
        ("Madrugada (Normalizou)", 26.8),
        ("Porta do painel aberta!", 42.0) # Deve ser Anomalia!
    ]
    
    for descricao, valor in testes_ccm:
        anomalia = ia_ccm.verificar_anomalia(valor)
        icone = "🔥 ALARME (Sobreaquecimento)" if anomalia else "❄️ OK"
        print(f"  -> {descricao}: Lendo {valor}°C | Resultado: {icone}")
        time.sleep(0.5)
        
    print("\n✅ Teste de sanidade das IAs concluído com sucesso!")

if __name__ == "__main__":
    testar_maquinas_e_ias()