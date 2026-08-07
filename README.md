Markdown
# Smart Motor Health Monitoring Platform

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=flat&logo=docker&logoColor=white)](https://www.docker.com/)
[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=flat&logo=fastapi)](https://fastapi.tiangolo.com/)
[![MQTT](https://img.shields.io/badge/MQTT-660066?style=flat&logo=mqtt&logoColor=white)](https://mqtt.org/)
[![InfluxDB](https://img.shields.io/badge/InfluxDB-22ADF6?style=flat&logo=InfluxDB&logoColor=white)](https://www.influxdata.com/)



## Plataforma IIoT de Manutenção Preditiva para Motores Elétricos usando Modelo Térmico I²t e Machine Learning

---

## Sobre o Projeto

O **Smart CCM Motor Health Monitoring Platform** é uma plataforma de monitoramento industrial desenvolvida para análise da saúde operacional de motores elétricos.

A solução combina aquisição de dados reais de campo através de **ESP32 com sensor de corrente por efeito Hall**, comunicação industrial utilizando **MQTT**, processamento em backend com **FastAPI**, modelo físico térmico baseado em **I²t** e inteligência artificial utilizando **Isolation Forest** para identificação de desvios no comportamento térmico dos ativos.

O objetivo é transformar dados elétricos coletados no chão de fábrica em informações inteligentes para apoiar estratégias de **manutenção preditiva**.

---

##  Arquitetura da Solução

O fluxo foi desenhado para garantir resiliência desde a extração do dado físico até a visualização no dashboard corporativo.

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

# Principais Características

## Aquisição de Campo

- ESP32 embarcado
- Sensor clamp de efeito Hall
- Medição de corrente RMS
- Comunicação Ethernet RJ45
- Protocolo MQTT

---

## Backend Industrial

- Python
- FastAPI
- Pydantic
- Processamento orientado a eventos
- Validação de dados MQTT

---

## Modelo Físico

- Modelo térmico baseado em I²t
- Estimativa de esforço térmico
- Avaliação do comportamento do motor

---

## Inteligência Artificial

- Isolation Forest
- Aprendizado de comportamento normal
- Detecção de desvios térmicos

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

### 1. Modelo Térmico (I²t)
A energia térmica acumulada que degrada o isolamento de um motor é proporcional ao quadrado da corrente pelo tempo de exposição ($E \propto I^2 \cdot t$). O backend processa continuamente um Digital Twin térmico do motor, cruzando:
* Corrente real aplicada (RMS).
* Tempo de rampa e operação contínua.
* Curva de dissipação térmica do estator.

### 2. Machine Learning (Isolation Forest)
Com o gêmeo digital modelado, o algoritmo de detecção de anomalias não precisa adivinhar o que é um pico de partida. O modelo treina especificamente sobre o **estresse térmico consolidado**, identificando rapidamente:
* Sobrecargas térmicas silenciosas.
* Degradação progressiva dos rolamentos (refletida no esforço do eixo).
* Fugas de padrão histórico (Drift de comportamento).

---

## Aquisição e Comunicação (Edge & OT)

A coleta de dados foi projetada para ambientes industriais severos.

* **Isolamento Galvânico:** Sensoriamento por efeito Hall via Clamp (zero interferência no circuito de potência).
* **Processamento na Borda:** Matemática do RMS executada direto no microcontrolador (C++).
* **Resiliência de Rede:** Conexão Ethernet (RJ45) mitigando ruídos eletromagnéticos inerentes ao chão de fábrica, com transmissão via protocolo leve MQTT.
---

# Modelo Térmico I²t

O efeito térmico provocado pela corrente elétrica possui relação com:

```
Energia térmica ∝ I² × t
```

Onde:

| Variável | Descrição |
|-|-|
| I | Corrente RMS |
| t | Tempo de exposição |
| I²t | Energia térmica acumulada |

O modelo estima o esforço térmico acumulado do motor considerando:

- corrente aplicada;
- tempo de operação;
- dissipação térmica;
- características do ativo.

---

# Machine Learning

## Isolation Forest

O Isolation Forest identifica comportamentos fora do padrão esperado.

As entradas do modelo são variáveis derivadas do modelo térmico:

```python
features = [
    i2t_value,
    ccm_temperature,
]
```

O algoritmo pode identificar:

- sobrecarga térmica;
- aquecimento anormal;
- degradação progressiva;
- comportamento diferente do histórico.

---

# Comunicação MQTT

## Exemplo de publicação ESP32

Tópico:

```
factory/motor/M01/telemetry
```

Payload:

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

# Estrutura do Projeto

```
smart-ccm-motor-health-monitoring/

├── firmware/
│   └── esp32/

├── backend-python/app
│
│   ├── api/
│   │   └── lifespan.py
│   │   └── routes.py
│   │
│   ├── core/
│   │   └── config.py
│   │
│   ├── domain/
│   │   └── data_entry_model.py
│   │   └── gemeo_digital.py
│   │  
│   │  
│   ├── services/
│   │   └── data_handler.py
│   │  
│   ├── infra/
│       ├── anomaly_detector.py
│       └── database.py
│       └── mqtt.py

├── infrastructure/

│   ├── mosquitto/
│   ├── influxdb/
│   └── grafana/
│   └── simulator/
│       └── node-red/


├── docs/
│    └── images/
│        └── grafana-dashboard/
└── docker-compose.yml
```

---

# Instalação

## Pré-requisitos

- Docker
- Docker Compose
- Python 3.11+

---

## Clonar

```bash
git clone https://github.com/seuusuario/smart-ccm-motor-health-monitoring.git

cd smart-ccm-motor-health-monitoring
```

---

## Configuração

Criar arquivo:

```
backend/.env
```

Exemplo:

```env
MQTT_HOST=mosquitto
MQTT_PORT=1883

INFLUX_URL=http://influxdb:8086
INFLUX_TOKEN=change_me
INFLUX_BUCKET=industrial
```

---

## Executar

```bash
docker compose up --build
```

---

# Serviços

| Serviço | Porta |
|-|-|
| FastAPI | 8000 |
| MQTT | 1883 |
| InfluxDB | 8086 |
| Grafana | 3000 |

---

# Dashboard Grafana



Exemplo:

![Grafana Dashboard](docs/images/grafana-dashboard/Grafana.png)

Indicadores apresentados:

- corrente RMS;
- valor I²t;
- temperatura do CCM;
- score de anomalia;
- grafico de tendências.

---

# Simulação Node-RED

O projeto possui uma camada de simulação utilizando Node-RED para testes sem hardware físico.

Utilizado para:

- desenvolvimento;
- validação do pipeline;
- demonstração da arquitetura.

Fluxo:

``` mermaid
flowchart LR
    A[Node-RED] --> B[MQTT]
    B --> C[Backend]
```

---

# Roadmap

## Implementado

- [x] Aquisição ESP32
- [x] Sensor Hall
- [x] Comunicação MQTT
- [x] Backend FastAPI
- [x] Modelo I²t
- [x] Persistência InfluxDB
- [x] Dashboard Grafana
- [x] Detecção de anomalias


## Próximas evoluções

- [ ] MQTT com TLS
- [ ] OTA Firmware ESP32
- [ ] Alertas automáticos
- [ ] Gestão de múltiplos ativos
- [ ] Edge Computing
- [ ] Histórico de manutenção

---


## Tecnologias Utilizadas

| Camada | Stack Tecnológica |
|---|---|
| **Hardware / OT** | ESP32, Sensor de Corrente Clamp Hall |
| **Comunicação** | MQTT (Mosquitto Broker), Ethernet RJ45 |
| **Backend / IT** | Python 3.11, FastAPI, Pydantic |
| **Data & AI** | Scikit-Learn (Isolation Forest), InfluxDB (Time-Series) |
| **Visualização** | Grafana |
| **Infraestrutura** | Docker, Docker Compose |


