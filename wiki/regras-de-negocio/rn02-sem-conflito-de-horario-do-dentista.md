---
title: "RN02 — Sem conflito de horário do dentista"
type: regra-de-negocio
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/]
tags: [regra-de-negocio, rn02]
---

# RN02 — Sem conflito de horário do dentista

## Enunciado
Um dentista não pode ter duas consultas no mesmo horário.

## Evidência
Diagramas de sequência (agendamento) e de atividade: o sistema verifica a disponibilidade e informa que o dentista já possui consulta. [confirmado]

## Onde se aplica
[Consulta](../entidades/consulta.md), [Dentista](../entidades/dentista.md); casos de uso [Cadastrar consulta](../casos-de-uso/cadastrar-consulta.md), [Reagendar consulta](../casos-de-uso/reagendar-consulta.md) e [Verificar disponibilidade](../casos-de-uso/verificar-disponibilidade.md).

## Como é garantida
Verificação no backend (`ConsultaRepository`). As políticas RLS não cobrem esta regra. Status considerados e duração: [pendente]

## Pendências
[P01](../pendencias/p01-quem-confirma-a-consulta.md)

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md) · [Minimundo](../../raw/dominio/minimundo.md) · [Políticas de acesso](../politicas/visao-geral.md)
