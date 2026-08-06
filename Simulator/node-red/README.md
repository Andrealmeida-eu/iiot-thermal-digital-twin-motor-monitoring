# Industrial IoT Simulator - Node-RED


## Visão Geral

Este módulo simula ativos industriais conectados a uma arquitetura IIoT.

O Node-RED atua como um gateway de borda (Edge Gateway),
gerando dados de telemetria e publicando mensagens MQTT
para o broker industrial.


## Ativos Simulados

Atualmente são simulados:

| Equipamento | Variáveis |
|---|---|
| Motor 001 | Corrente, tensão, temperatura, vibração |
| Motor 002 | Corrente, tensão, temperatura, vibração |
| Motor 003 | Corrente, tensão, temperatura, vibração |


## Dados Gerados

Exemplo:

```json
{
 "asset_id":"motor_001",
 "timestamp":"2026-08-05T20:00:00Z",
 "temperature":65.4,
 "current":18.2,
 "vibration":3.5,
 "rpm":1750,
 "status":"RUNNING"
}