---
title: "RN09 — Uso de equipamento registrado pelo dentista"
type: regra-de-negocio
status: rascunho
created: 2026-12-11
updated: 2026-12-11
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/]
tags: [regra-de-negocio, rn09]
---

# RN09 — Uso de equipamento registrado pelo dentista

## Enunciado
O dentista registra os equipamentos usados nas próprias consultas, com a data de uso.

## Evidência
Minimundo (data de uso) e política INSERT de `consulta_equipamento` só para o dentista da consulta. [confirmado]

## Onde se aplica
[Uso de equipamento](../entidades/uso-equipamento.md), [Equipamento](../entidades/equipamento.md), [Consulta](../entidades/consulta.md).

## Como é garantida
RLS ([`consulta_equipamento`](../politicas/consulta-equipamento.md)); sem UPDATE nem DELETE.

## Pendências
nenhuma

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md) · [Minimundo](../../raw/dominio/minimundo.md) · [Políticas de acesso](../politicas/visao-geral.md)
