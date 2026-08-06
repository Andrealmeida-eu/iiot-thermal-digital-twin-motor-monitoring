# Smart CCM Motor Health Monitoring Platform

![Architecture](docs/images/architecture.png)

## Plataforma IIoT de Manutenção Preditiva para Motores Elétricos usando Modelo Térmico I²t e Machine Learning

---

## Sobre o Projeto

O **Smart CCM Motor Health Monitoring Platform** é uma plataforma de monitoramento industrial desenvolvida para análise da saúde operacional de motores elétricos.

A solução combina aquisição de dados reais de campo através de **ESP32 com sensor de corrente por efeito Hall**, comunicação industrial utilizando **MQTT**, processamento em backend com **FastAPI**, modelo físico térmico baseado em **I²t** e inteligência artificial utilizando **Isolation Forest** para identificação de desvios no comportamento térmico dos ativos.

O objetivo é transformar dados elétricos coletados no chão de fábrica em informações inteligentes para apoiar estratégias de **manutenção preditiva**.

---

# Arquitetura da Solução

```mermaid
flowchart LR

A[Motor Industrial]
-->
B[Sensor Clamp Hall]
-->
C[ESP32 Ethernet RJ45]

C
-->
D[MQTT Broker Mosquitto]

D
-->
E[Backend FastAPI]

E
-->
F[Modelo Térmico I²t]

F
-->
G[Isolation Forest]

G
-->
H[InfluxDB]

H
-->
I[Grafana Dashboard]
```

---

# Fluxo de Dados

```
Motor Elétrico

      |
      |
Corrente RMS

      |
      |

ESP32 + Sensor Hall

      |
      |
      MQTT

      |
      |

Backend FastAPI

      |
      |

Modelo Digital Twin I²t

      |
      |

Estado térmico estimado

      |
      |

Machine Learning

      |
      |

Detecção de anomalia

      |
      |

InfluxDB

      |
      |

Grafana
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

# Diferencial Técnico

## Abordagem Híbrida: Modelo Físico + Machine Learning

O diferencial da solução é combinar conhecimento físico do equipamento com inteligência artificial.

A corrente elétrica medida pelo ESP32 não é analisada diretamente pelo algoritmo de Machine Learning.

Ela alimenta um modelo térmico baseado em I²t.

O aprendizado acontece sobre o comportamento térmico resultante.

```
Corrente RMS

      ↓

Modelo I²t

      ↓

Estado térmico

      ↓

Machine Learning

      ↓

Diagnóstico
```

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
- temperatura do ambiente CCM;
- características do ativo.

---

# Machine Learning

## Isolation Forest

O Isolation Forest identifica comportamentos fora do padrão esperado.

As entradas do modelo são variáveis derivadas do modelo térmico:

```python
features = [
    i2t_value,
    thermal_state,
    estimated_temperature,
    ccm_temperature,
    thermal_variation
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
    "motor_id": "M01",
    "timestamp": "2026-08-05T20:00:00Z",
    "current_rms": 18.7
}
```

---

# Dados após processamento

```json
{
    "motor_id": "M01",
    "current_rms": 18.7,
    "i2t_value": 15320,
    "thermal_state": 72.4,
    "anomaly_score": 0.02,
    "status": "NORMAL"
}
```

---

# Estrutura do Projeto

```
smart-ccm-motor-health-monitoring/

├── firmware/
│   └── esp32/

├── backend/
│
│   ├── mqtt/
│   │   └── subscriber.py
│   │
│   ├── models/
│   │   └── motor.py
│   │
│   ├── thermal_model/
│   │   └── i2t_engine.py
│   │
│   ├── machine_learning/
│       ├── training.py
│       └── isolation_forest.py
│

├── infrastructure/

│   ├── mosquitto/
│   ├── influxdb/
│   └── grafana/

├── simulation/

│   └── node-red/

├── docs/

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

Adicionar imagens:

```
docs/images/

├── grafana-dashboard.png
├── motor-health.png
└── anomaly-panel.png
```

Exemplo:

![Grafana Dashboard](docs/images/grafana-dashboard.png)

Indicadores apresentados:

- corrente RMS;
- valor I²t;
- estado térmico;
- temperatura estimada;
- score de anomalia;
- histórico operacional.

---

# Simulação Node-RED

O projeto possui uma camada de simulação utilizando Node-RED para testes sem hardware físico.

Utilizado para:

- desenvolvimento;
- validação do pipeline;
- demonstração da arquitetura.

Fluxo:

```
Node-RED

    ↓

MQTT

    ↓

Backend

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

# Tecnologias

| Categoria | Tecnologia |
|-|-|
| Hardware | ESP32 |
| Sensor | Clamp Hall |
| Comunicação | MQTT |
| Backend | FastAPI |
| Linguagem | Python |
| Banco Temporal | InfluxDB |
| Dashboard | Grafana |
| Machine Learning | Isolation Forest |
| Infraestrutura | Docker |

---

# Autor

Seu Nome

Projeto desenvolvido como estudo aplicado em:

- Internet Industrial das Coisas (IIoT)
- Indústria 4.0
- Manutenção Preditiva
- Digital Twin
- Machine Learning aplicado à engenharia
