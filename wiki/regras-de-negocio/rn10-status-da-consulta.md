---
title: "RN10 — Status da consulta"
type: regra-de-negocio
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/]
tags: [regra-de-negocio, rn10]
---

# RN10 — Status da consulta

## Enunciado
A consulta tem status: agendada, confirmada, realizada ou cancelada.

## Evidência
Minimundo; coluna `status` no MER e nas classes. As transições permitidas e quem confirma não estão definidas. [confirmado]

## Onde se aplica
[Consulta](../entidades/consulta.md); casos de uso [Alterar status da consulta](../casos-de-uso/alterar-status-da-consulta.md), [Registrar comparecimento](../casos-de-uso/registrar-comparecimento.md), [Registrar falta](../casos-de-uso/registrar-falta.md).

## Como é garantida
Backend. Transições: [pendente]

## Pendências
[P01](../pendencias/p01-quem-confirma-a-consulta.md), [P03](../pendencias/p03-status-de-falta-e-comparecimento.md)

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md) · [Minimundo](../../raw/dominio/minimundo.md) · [Políticas de acesso](../politicas/visao-geral.md)
