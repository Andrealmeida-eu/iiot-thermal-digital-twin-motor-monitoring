# Smart CCM Motor Health Monitoring Platform

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=flat&logo=docker&logoColor=white)](https://www.docker.com/)
[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=flat&logo=fastapi)](https://fastapi.tiangolo.com/)
[![MQTT](https://img.shields.io/badge/MQTT-660066?style=flat&logo=mqtt&logoColor=white)](https://mqtt.org/)
[![InfluxDB](https://img.shields.io/badge/InfluxDB-22ADF6?style=flat&logo=InfluxDB&logoColor=white)](https://www.influxdata.com/)

**Plataforma IIoT de Manutenção Preditiva para Motores e Servomotores Elétricos usando Gêmeo Digital Térmico ($I^2t$) e Machine Learning.**

---

## Sobre o Projeto

O **Smart CCM Motor Health Monitoring Platform** é uma plataforma de monitoramento industrial desenvolvida para análise da saúde operacional de motores elétricos.

A solução combina aquisição de dados reais de campo através de **ESP32 com sensor de corrente por efeito Hall**, comunicação industrial via **MQTT**, processamento em backend com **FastAPI**, modelo físico térmico baseado em **$I^2t$** e inteligência artificial utilizando **Isolation Forest** para identificação de desvios no comportamento térmico dos ativos.

O objetivo é transformar dados elétricos coletados no chão de fábrica em diagnósticos acionáveis para estratégias de **manutenção preditiva**.

---

## Arquitetura da Solução

O fluxo foi desenhado para garantir resiliência desde a extração do dado físico até a visualização em tempo real.

```mermaid
flowchart TD
    A[Servo Motor Industrial] -->|Sinal Analógico| B[Sensor Clamp Hall]
    B -->|Cálculo RMS na Borda| C[ESP32 Ethernet RJ45]
    C -->|Payload JSON| D[MQTT Broker Mosquitto]
    D -->|Mensageria| E[Backend FastAPI]
    E -->|Processamento Contínuo| F[Modelo Digital Twin I²t]
    F -->|Features Térmicas| G[Isolation Forest]
    G -->|Diagnóstico e Anomalias| H[(InfluxDB)]
    H -->|Time-Series| I[Grafana Dashboard]
```

---

## O Diferencial Técnico: Abordagem Híbrida

A maioria das soluções de mercado aplica Machine Learning diretamente sobre os dados brutos de corrente. Este projeto eleva o rigor da engenharia ao combinar as leis da física com inteligência artificial.

```mermaid
flowchart LR
    A[Corrente RMS] --> B[Modelo Físico I²t]
    B --> C[Estado Térmico Estimado]
    C --> D[Machine Learning]
    D --> E[Diagnóstico Preditivo]
```

### 1. Modelo Térmico ($I^2t$)
A energia térmica acumulada que degrada o isolamento de um motor é proporcional ao quadrado da corrente pelo tempo de exposição ($E \propto I^2 \cdot t$). O backend processa continuamente um Gêmeo Digital térmico (`gemeo_digital.py`), cruzando:

| Variável | Descrição |
| --- | --- |
| **I** | Corrente RMS medida em campo |
| **t** | Tempo de rampa e operação contínua |
| **I²t** | Energia térmica acumulada (considerando curva de dissipação do estator) |

### 2. Machine Learning (Isolation Forest)
Com o gêmeo digital modelado, o algoritmo de detecção de anomalias (`anomaly_detector.py`) não precisa adivinhar o que é um pico normal de partida. O modelo treina sobre o **estresse térmico consolidado** e a temperatura do painel:

```python
features = [
    i2t_value,
    ccm_temperature,
]
```

Com isso, o pipeline identifica rapidamente:
* Sobrecargas térmicas silenciosas e aquecimento anormal;
* Degradação progressiva de rolamentos (refletida no esforço do eixo);
* Fugas de padrão histórico (*drift* de comportamento).

---

## Aquisição e Comunicação (Edge & OT)

A coleta de dados foi projetada para ambientes industriais severos:

* **Isolamento Galvânico:** Sensoriamento por efeito Hall via Clamp (zero interferência no circuito de potência).
* **Processamento na Borda:** Cálculo do RMS executado diretamente no microcontrolador ESP32.
* **Resiliência de Rede:** Conexão Ethernet (RJ45) mitigando ruídos eletromagnéticos do chão de fábrica, com transmissão leve via MQTT.

### Exemplo de Publicação MQTT

**Tópico:**
```text
factory/motor/M01/telemetry
```

**Payload:**
```json
{
  "gira_tubo": 0.3,
  "feeder": 0.9,
  "temperatura_ccm": 65.4,
  "tesoura": 18.2,
  "distribuidor": 3.5,
  "t1": 2.7,
  "roda": 3.2,
  "t2": 2.5
}
```

---

## Dashboard Grafana

![Grafana Dashboard](docs/images/grafana-dashboard/Grafana.png)

Indicadores apresentados:
* Corrente RMS;
* Valor $I^2t$;
* Temperatura do CCM;
* Score de anomalia;
* Gráfico de tendências históricas.

---

## Simulação com Node-RED

O repositório inclui um fluxo pronto em **Node-RED** (`infrastructure/Simulator/node-red/flows.json`) para simular telemetria industrial sem necessidade de hardware físico — ideal para desenvolvimento, validação do pipeline e demonstração da arquitetura.

```mermaid
flowchart LR
    A[Node-RED] --> B[MQTT]
    B --> C[Backend FastAPI]
```

---

## Estrutura do Projeto

```text
iiot-thermal-digital-twin-motor-monitoring/
├── backend-python/
│   ├── Dockerfile
│   ├── main.py
│   ├── requirements.txt
│   └── app/
│       ├── api/
│       │   ├── lifespan.py
│       │   └── routes.py
│       ├── core/
│       │   └── config.py
│       ├── domain/
│       │   ├── data_entry_model.py
│       │   ├── gemeo_digital.py
│       │   └── models.py
│       ├── infra/
│       │   ├── anomaly_detector.py
│       │   ├── database.py
│       │   └── mqtt.py
│       └── services/
│           └── data_handler.py
├── infrastructure/
│   ├── grafana/
│   │   └── grafana-dashboard.json
│   └── Simulator/
│       └── node-red/
│           ├── README.md
│           └── flows.json
├── docs/
│   └── images/
│       └── grafana-dashboard/
│           └── Grafana.png
└── docker-compose.yml
```

---

## Como Executar

### Pré-requisitos
* Docker e Docker Compose

### 1. Clone o repositório
```bash
git clone [https://github.com/Andrealmeida-eu/iiot-thermal-digital-twin-motor-monitoring.git](https://github.com/Andrealmeida-eu/iiot-thermal-digital-twin-motor-monitoring.git)
cd iiot-thermal-digital-twin-motor-monitoring
```

### 2. Suba a stack com Docker Compose
```bash
docker compose up --build -d
```

### 3. Configure o Dashboard e o Simulador
* **Grafana:** Acesse a interface do Grafana e importe o arquivo `infrastructure/grafana/grafana-dashboard.json`.
* **Node-RED (opcional, para testes sem hardware):** Importe o fluxo `infrastructure/Simulator/node-red/flows.json` (mais detalhes em `infrastructure/Simulator/node-red/README.md`).

---

## Tecnologias Utilizadas

| Camada | Stack Tecnológica |
| --- | --- |
| **Hardware / OT** | ESP32, Sensor de Corrente Clamp Hall |
| **Comunicação** | MQTT (Mosquitto Broker), Ethernet RJ45 |
| **Backend / IT** | Python 3.11, FastAPI, Pydantic |
| **Data & AI** | Scikit-Learn (Isolation Forest), InfluxDB (Time-Series) |
| **Visualização & Simulação** | Grafana, Node-RED |
| **Infraestrutura** | Docker, Docker Compose |

---

## Roadmap

### Implementado
- [x] Aquisição ESP32 + Sensor Hall
- [x] Comunicação MQTT
- [x] Backend FastAPI orientado a eventos
- [x] Modelo Térmico $I^2t$ (Gêmeo Digital)
- [x] Detecção de anomalias com Isolation Forest
- [x] Persistência em InfluxDB e Dashboard Grafana
- [x] Simulador de telemetria com Node-RED

### Próximos Passos
- [ ] Suíte de testes automatizados com `pytest`
- [ ] Pipeline de CI com GitHub Actions
