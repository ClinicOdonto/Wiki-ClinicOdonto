---
title: "RN11 — Horário indisponível"
type: regra-de-negocio
status: rascunho
created: 2026-12-11
updated: 2026-12-11
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/]
tags: [regra-de-negocio, rn11]
---

# RN11 — Horário indisponível

## Enunciado
Se o horário estiver ocupado, o sistema informa a indisponibilidade e a recepcionista tenta outro horário ou cancela o agendamento.

## Evidência
Diagrama de atividade do agendamento. [confirmado]

## Onde se aplica
Casos de uso [Cadastrar consulta](../casos-de-uso/cadastrar-consulta.md) e [Reagendar consulta](../casos-de-uso/reagendar-consulta.md).

## Como é garantida
Fluxo de interface e backend.

## Pendências
nenhuma

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md) · [Minimundo](../../raw/dominio/minimundo.md) · [Políticas de acesso](../politicas/visao-geral.md)
