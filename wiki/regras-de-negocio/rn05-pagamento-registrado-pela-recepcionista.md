---
title: "RN05 — Pagamento registrado pela recepcionista"
type: regra-de-negocio
status: rascunho
created: 2026-12-11
updated: 2026-12-14
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/]
tags: [regra-de-negocio, rn05]
---

# RN05 — Pagamento registrado pela recepcionista

## Enunciado
O pagamento é registrado por uma recepcionista e possui forma de pagamento (exemplos no Minimundo: PIX, cartão de crédito, cartão de débito, dinheiro) e status próprio (exemplos: pago, pendente, cancelado).

## Evidência
Minimundo; relação *registra* do MER; `Pagamento.idRecepcionista` no relacional. [confirmado]

## Onde se aplica
[Pagamento](../entidades/pagamento.md), [Recepcionista](../entidades/recepcionista.md).

## Como é garantida
RLS: só a recepcionista cria, altera e exclui pagamentos ([`pagamento`](../politicas/pagamento.md)). Transições de status: [pendente]

## Pendências
nenhuma

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md) · [Minimundo](../../raw/dominio/minimundo.md) · [Políticas de acesso](../politicas/visao-geral.md)
