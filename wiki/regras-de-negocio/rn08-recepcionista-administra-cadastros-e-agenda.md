---
title: "RN08 — Recepcionista administra cadastros e agenda"
type: regra-de-negocio
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/]
tags: [regra-de-negocio, rn08]
---

# RN08 — Recepcionista administra cadastros e agenda

## Enunciado
A recepcionista administra cadastros (pacientes, dentistas, especialidades, categorias, equipamentos), agenda e pagamentos.

## Evidência
Políticas com `is_recepcionista()`; comentários dos scripts a chamam de "(ADM)". [confirmado]

## Onde se aplica
[Paciente](../entidades/paciente.md), [Dentista](../entidades/dentista.md), [Especialidade](../entidades/especialidade.md), [Categoria de equipamento](../entidades/categoria-equipamento.md), [Equipamento](../entidades/equipamento.md), [Consulta](../entidades/consulta.md), [Pagamento](../entidades/pagamento.md).

## Como é garantida
Políticas RLS; ver [visão geral](../politicas/visao-geral.md).

## Pendências
[C08](../historico/questoes-documentais/c08-administrador-como-ator.md)

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md) · [Minimundo](../../raw/dominio/minimundo.md) · [Políticas de acesso](../politicas/visao-geral.md)
