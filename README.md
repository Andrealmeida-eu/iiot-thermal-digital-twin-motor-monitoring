Markdown
# 🏭 Smart CCM Motor Health Monitoring Platform

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=flat&logo=docker&logoColor=white)](https://www.docker.com/)
[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=flat&logo=fastapi)](https://fastapi.tiangolo.com/)
[![MQTT](https://img.shields.io/badge/MQTT-660066?style=flat&logo=mqtt&logoColor=white)](https://mqtt.org/)
[![InfluxDB](https://img.shields.io/badge/InfluxDB-22ADF6?style=flat&logo=InfluxDB&logoColor=white)](https://www.influxdata.com/)

> **Plataforma IIoT Edge-to-Cloud 100% não invasiva para Manutenção Preditiva de Motores Elétricos utilizando Gêmeo Digital Térmico (I²t) e Machine Learning (Isolation Forest).**

---

## 📖 Sobre o Projeto

O **Smart CCM Motor Health Monitoring Platform** é uma solução de arquitetura industrial projetada para analisar e prever a saúde operacional de motores elétricos críticos em Centros de Controle de Motores (CCM). 

Contornando a complexidade de CLPs proprietários, a solução utiliza hardware **ESP32 com sensores de Corrente de Efeito Hall (Clamp)** para aquisição de dados na borda (Edge) de forma totalmente isolada e segura. Os dados fluem via Ethernet/MQTT para um backend de alta performance, onde um modelo matemático estima o estresse térmico do motor ($I^2t$) e algoritmos de Inteligência Artificial detectam anomalias preventivamente.

---

## 🏗️ Arquitetura da Solução

O sistema foi desenhado para ser resiliente, descentralizado e suportar alta frequência de amostragem no chão de fábrica:

```mermaid
flowchart LR
    subgraph Edge Nível de Campo
        A[Motor Industrial] -. Clamp .-> B[Sensor Efeito Hall]
        B --> C[ESP32 Ethernet RJ45]
    end

    subgraph Mensageria
        C -- Payload JSON --> D[MQTT Broker Mosquitto]
    end

    subgraph Processamento Analítico
        D --> E[Backend Python / FastAPI]
        E --> F[Digital Twin Térmico I²t]
        F --> G[Machine Learning: Isolation Forest]
    end

    subgraph Dados & Visualização
        G --> H[(InfluxDB Time-Series)]
        H --> I[Grafana Dashboards]
    end
🧠 O Diferencial Técnico: Gêmeo Digital + IA
A maioria das soluções de mercado aplica Machine Learning diretamente na corrente bruta, o que gera falsos positivos em motores com variação de carga (ex: servo motores).

Nossa Abordagem Híbrida:

A corrente RMS entra num Modelo Físico-Matemático (I 
2
 t).

Este modelo gera um estado térmico virtual do motor em tempo real (Gêmeo Digital).

A Inteligência Artificial (Isolation Forest) avalia este comportamento térmico, detetando anomalias estruturais, desgaste de rolamentos ou falhas de refrigeração antes que o motor desarme.

📐 O Modelo Térmico (I 
2
 t)
O efeito térmico provocado pela corrente elétrica possui relação com a fórmula da energia térmica acumulada:

Energia Térmica ∝ I 
2
 ×t

Onde o motor engine em Python processa dinamicamente a corrente aplicada (I), o tempo de exposição (t), a dissipação de calor baseada nas especificações de catálogo do ativo e a temperatura ambiente do CCM.

🤖 Detecção de Anomalias (Isolation Forest)
Um modelo de aprendizado não-supervisionado treinado com dados operacionais sadios. As features enviadas ao modelo derivam do nosso Gêmeo Digital:

Python
features = [
    i2t_value,              # Carga térmica acumulada
    thermal_state,          # % do limite térmico alcançado
    estimated_temperature,  # Temperatura do enrolamento
    ccm_temperature,        # Fator de resfriamento ambiente
    thermal_variation       # Derivada da temperatura (dT/dt)
]
📡 Comunicação e Estrutura de Dados (MQTT)
Toda a arquitetura é orientada a eventos, garantindo desacoplamento entre a coleta e o armazenamento.

Exemplo de Payload enviado pelo ESP32 (Tópico: factory/motor/M01/telemetry):

JSON
{
    "motor_id": "M01",
    "timestamp": "2026-08-05T20:00:00Z",
    "current_rms": 18.7
}
Objeto salvo no Time-Series DB após o processamento do Backend:

JSON
{
    "motor_id": "M01",
    "current_rms": 18.7,
    "i2t_value": 15320,
    "thermal_state_percent": 72.4,
    "anomaly_score": 0.02,
    "status": "NORMAL"
}
📁 Estrutura do Repositório
Plaintext
smart-ccm-health-monitoring/
├── firmware/              # Código fonte C/C++ do Edge Node (ESP32)
├── backend/               # Motor de cálculo, APIs e MQTT subscriber (Python)
│   ├── mqtt/
│   ├── models/
│   ├── thermal_model/     # Lógica do limite I²t
│   └── machine_learning/  # Treinamento e inferência do Isolation Forest
├── infrastructure/        # Arquivos Docker para subir o stack (Broker, DB, Viz)
├── simulation/            # Fluxos Node-RED para simulação de dados sem hardware
├── docs/                  # Diagramas e documentação detalhada
└── docker-compose.yml     # Orquestração geral do ambiente
⚙️ Instalação e Execução (Quick Start)
Pré-requisitos
Docker e Docker Compose instalados.

Python 3.11+ (caso queira correr o backend fora do contentor).

1. Clonar o repositório
Bash
git clone [https://github.com/seuusuario/smart-ccm-motor-health-monitoring.git](https://github.com/seuusuario/smart-ccm-motor-health-monitoring.git)
cd smart-ccm-motor-health-monitoring
2. Configurar Variáveis de Ambiente
Crie o ficheiro base no diretório do backend:

Bash
cp backend/.env.example backend/.env
(Edite o .env com as suas credenciais do InfluxDB e portas, se necessário).

3. Subir a Infraestrutura
Bash
docker-compose up --build -d
Serviço	URL / Porta
🟢 FastAPI Docs	http://localhost:8000/docs
🟡 MQTT Broker	localhost:1883
🔵 InfluxDB	http://localhost:8086
🟠 Grafana	http://localhost:3000
(A simulação de injeção de dados pode ser ativada importando o fluxo contido na pasta /simulation no Node-RED).

📊 Dashboard Grafana
A visualização entrega ferramentas tanto para a operação (visão geral) quanto para a engenharia de confiabilidade (deep-dive).

(Nota: Adicione as imagens reais do seu projeto na pasta docs/images/ para que apareçam aqui)

Painel principal exibindo Anomaly Score, I²t em tempo real e baseline de temperatura.

🚀 Roadmap
[x] Aquisição via ESP32 + Sensor de Efeito Hall (Não Invasivo).

[x] Broker MQTT e subscrição de tópicos implementada.

[x] Backend FastAPI operando assincronamente.

[x] Gêmeo Digital: Modelo de estresse I²t validado.

[x] Machine Learning: Isolation Forest em operação.

[x] Dashboards InfluxDB + Grafana entregues.

[ ] Implementação de TLS/SSL no fluxo MQTT.

[ ] Gestão remota de múltiplos ativos industriais.

[ ] Integração com sistema de alertas (Telegram / Teams) em caso de anomalia severa.

🧑‍💻 Autor
[Seu Nome / Lucas Larrosa] Engenheiro Mecatrônico | Analista de Automação Industrial

Projeto desenvolvido como portefólio prático de engenharia focado em Integração OT/IT, superando desafios reais do chão de fábrica através da aplicação de Internet Industrial das Coisas (IIoT) e Ciência de Dados.
