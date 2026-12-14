---
title: "Escalabilidade de bancos de dados"
type: sintese
status: rascunho
created: 2026-12-11
updated: 2026-12-11
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [escalabilidade, indices, filas]
---

# Escalabilidade de bancos de dados

## Definição
Capacidade de suportar mais usuários, requisições e volume de dados **mantendo desempenho estável**. **[confirmado]** (Lab 03)

## Como funciona
Tópicos do slide registrados no relatório **[confirmado]**; as explicações curtas são conhecimento geral:
- **Vertical × horizontal:** mais recursos em uma máquina × mais máquinas.
- **Medir desempenho** antes de agir.
- **Índices:** achar registros sem percorrer todas as linhas (têm custo em escrita e espaço).
- **Distribuir leituras** (por exemplo, réplicas de leitura **[inferido]**).
- **Reorganizar dados e processamento** (por exemplo, particionamento **[inferido]**).
- **Processamento assíncrono com filas.**
- **Ordem recomendada** para escalar, evitando complexidade prematura.

## Aplicação no ClinicOdonto
O projeto aplicou **cache** ([Lab 04](../labs/2026-09-23-backend.md) e [Lab 06](../labs/2026-11-04-cap-acid-base.md)). Uso de índices, réplicas ou filas: **[pendente]** (sem evidência).

## Relação com outros conceitos
[Cache-Aside](cache-aside.md) · [CAP, ACID e BASE](cap-acid-base.md).

## Fontes e evidências
- [Relatório — Lab 03, p. 5](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf) · slides no Canva (não ingeridos).
