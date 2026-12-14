---
title: "P02 — Estoque de equipamentos"
type: pendencia
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/dominio/minimundo.md, raw/diagramas/]
tags: [pendencia, p02]
---

# P02 — Estoque de equipamentos

- **Tipo:** Pergunta em aberto
- **Situação:** melhoria opcional; depende de decisão de escopo

## Descrição
Se o equipamento tem estoque ou quantidade.

## O que as fontes dizem
Minimundo e MER: identificação, nome, marca, custo e validade.

## O que falta
Nada sobre quantidade.

## Páginas afetadas
[Equipamento](../entidades/equipamento.md)

## Critério para entrar no escopo
Só transformar em implementação se a clínica precisar controlar quantidade disponível, entradas, saídas, reposição ou alertas de estoque. A ausência de quantidade no modelo atual não é tratada como defeito enquanto esse recurso não fizer parte do escopo aprovado.

## Fontes
[Minimundo](../../raw/dominio/minimundo.md) · [Diagramas MER](../entidades/diagramas-mer.md)
