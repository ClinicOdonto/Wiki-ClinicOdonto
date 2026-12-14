---
title: "RN06 — Só o dentista escreve no prontuário"
type: regra-de-negocio
status: rascunho
created: 2026-12-11
updated: 2026-12-11
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/]
tags: [regra-de-negocio, rn06]
---

# RN06 — Só o dentista escreve no prontuário

## Enunciado
Só o dentista cria e altera registros de prontuário; ninguém os exclui pelas políticas atuais.

## Evidência
Políticas de `prontuario`: INSERT e UPDATE só para dentista; sem DELETE. [confirmado]

## Onde se aplica
[Prontuário](../entidades/prontuario.md); casos de uso [Registrar prontuário](../casos-de-uso/registrar-prontuario.md), [Alterar prontuário](../casos-de-uso/alterar-prontuario.md).

## Como é garantida
Políticas RLS ([`prontuario`](../politicas/prontuario.md)).

## Pendências
nenhuma

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md) · [Minimundo](../../raw/dominio/minimundo.md) · [Políticas de acesso](../politicas/visao-geral.md)
