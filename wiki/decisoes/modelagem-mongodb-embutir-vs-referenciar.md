---
title: "Decisão — Modelagem MongoDB: embutir × referenciar"
type: decisao
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [mongodb, modelagem]
---

# Decisão — Modelagem MongoDB: embutir × referenciar

- **Status:** implementada conforme o relatório; aprovação formal **[pendente]**
- **Data:** 2026-08-26
- **Responsáveis:** Isabel

## Contexto
Adaptar o modelo relacional da clínica para documentos no MongoDB (Lab 02).

## Alternativas consideradas
Embutir × referenciar por `ObjectId`. Outras alternativas **[pendente]**.

## Decisão
- **Embutir** em `Consultas`: `pagamento` e `tratamento`.
- **Referenciar:** `paciente_id`, `dentista_id` e `recepcionista_id` em `Consultas`; `paciente_id` em `Prontuario`.
- Collections: Paciente, Dentista, Recepcionista, Consultas e Prontuário.

## Justificativa
Ver [critérios](../sinteses/modelagem-documentos-mongodb.md).

## Consequências
Leitura única da consulta completa. Evita duplicação de dados de pessoas. Equipamentos, categorias e uso de equipamentos ficaram fora das 5 collections (**C06**); `tratamento` ficou em Consultas (**C05**).

## Evidências
- [Relatório — Lab 02](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf); [Pendências](../pendencias/visao-geral.md)
