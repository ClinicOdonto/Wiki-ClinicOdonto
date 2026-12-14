---
title: "Alterar status da consulta"
type: caso-de-uso
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/diagramas/diagrama-casos-de-uso.png]
tags: [caso-de-uso, alterar-status-da-consulta]
---

# Alterar status da consulta

- **Ator:** Recepcionista
- **Origem:** diagrama de casos de uso ([Diagramas UML](../fontes/diagramas-uml.md))

## Descrição
Muda o status da consulta (agendada, confirmada, realizada, cancelada). [confirmado]

## Fluxo
Fluxo detalhado não documentado nas fontes. [pendente]

## Entidades envolvidas
[Consulta](../entidades/consulta.md)

## Regras de negócio
[RN10](../regras-de-negocio/rn10-status-da-consulta.md)

## Permissões no banco (RLS)
Atualização de consultas: [`consultas`](../politicas/consultas.md) (recepcionista e dentista da consulta).

## Pendências
[P01](../pendencias/p01-quem-confirma-a-consulta.md), [P03](../pendencias/p03-status-de-falta-e-comparecimento.md)

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md) · [Políticas de acesso](../politicas/visao-geral.md)
