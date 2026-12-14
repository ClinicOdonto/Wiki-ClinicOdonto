---
title: "RN04 — Cada consulta gera um pagamento"
type: regra-de-negocio
status: em-revisao
created: 2026-12-11
updated: 2026-12-14
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/]
tags: [regra-de-negocio, rn04]
---

# RN04 — Cada consulta gera um pagamento

## Enunciado
Cada consulta gera um pagamento, referente ao serviço prestado.

## Evidência
Minimundo e MER (1:1). O relacional e o SQL colocam a chave em lados diferentes. [confirmado]

## Onde se aplica
[Consulta](../entidades/consulta.md), [Pagamento](../entidades/pagamento.md).

## Como é garantida
Chave `pagamento.id_consulta` no físico; `Consulta.idPagamento` no relacional (C13 em [Diagramas MER](../entidades/diagramas-mer.md)).

## Pendências
C13 (comparação da chave 1:1 em [Diagramas MER](../entidades/diagramas-mer.md))

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md) · [Minimundo](../../raw/dominio/minimundo.md) · [Políticas de acesso](../politicas/visao-geral.md)
