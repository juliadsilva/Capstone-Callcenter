# Modelo de Dados

## Objetivo

Persistir eventos do call center e disponibilizar métricas operacionais para visualização em tempo real.

## Fluxo

Producer → Kafka → Consumer → PostgreSQL → Power BI

## Tabela events

Armazena todos os eventos gerados pelo Producer.

Eventos suportados:

* call_received
* call_answered
* call_finished
* agent_pause

## Tabela operational_metrics

Armazena métricas agregadas calculadas pelo Consumer.

KPIs:

* SLA
* Tempo Médio de Atendimento (TMA)
* Tempo Médio de Espera
* Operadores Ativos
* Chamadas em Fila
* Taxa de Abandono
