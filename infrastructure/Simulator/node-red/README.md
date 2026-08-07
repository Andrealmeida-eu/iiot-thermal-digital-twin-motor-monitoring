

Este projeto implementa uma arquitetura de telemetria e manutenção preditiva não-invasiva para maquinário pesado industrial. A solução faz a ponte direta entre o chão de fábrica (OT) e a infraestrutura de dados (IT), bypassando sistemas proprietários de CLPs e garantindo isolamento galvânico.

**Atenção:** O ecossistema de dados deste repositório reflete uma implementação física validada em ambiente de produção hostil (chão de fábrica). 

## Implementação Física (Produção)

No ambiente real, a coleta de dados não depende de simulação. A arquitetura de borda (Edge) foi construída e implantada utilizando:

*   **Hardware:** Microcontrolador ESP32.
*   **Sensoriamento:** Sensores de Corrente de Efeito Hall (não-invasivos).
*   **Comunicação:** Conexão cabeada via módulo Ethernet (RJ45), garantindo resiliência e estabilidade contra interferências eletromagnéticas do ambiente industrial.
*   **Processamento na Borda:** O cálculo de corrente RMS é resolvido no próprio microcontrolador em C++, aliviando a rede e enviando apenas os payloads estruturados via protocolo MQTT para o broker industrial.

## Ambiente de Simulação (Laboratório / Dev)

Para fins de desenvolvimento contínuo, testes de carga no backend e demonstração deste portfólio, este repositório inclui um **Simulador de Ativos em Node-RED**.

O Node-RED atua aqui estritamente como um Mock/Edge Gateway virtual. Ele injeta dados de telemetria sintéticos e publica as mensagens MQTT no broker, replicando o comportamento exato dos ESP32 físicos. Isso permite rodar e testar toda a stack de dados e dashboards sem depender do maquinário real em operação.

##  Ativos Monitorados

O sistema monitora a corrente de motores críticos do processo. Atualmente, o payload (real e simulado) abrange os seguintes equipamentos:

| Equipamento          | Grandeza Monitorada |
|----------------------|---------------------|
| Gira Tubo            | Corrente (A)        |
| Feeder               | Corrente (A)        |
| Tesoura              | Corrente (A)        |
| Distribuidor         | Corrente (A)        |
| Transportador 1      | Corrente (A)        |
| Roda de Transferência| Corrente (A)        |
| Transportador 2      | Corrente (A)        |

## Estrutura do Payload de Dados

Os dados são empacotados e transmitidos via MQTT em formato JSON leve. Abaixo, um exemplo do payload gerado pela borda (seja pelo ESP32 ou pelo simulador Node-RED):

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