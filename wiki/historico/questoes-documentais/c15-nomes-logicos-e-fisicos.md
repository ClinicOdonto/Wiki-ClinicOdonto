---
title: "C15 — Nomes lógicos e físicos"
type: registro
status: resolvida
created: 2026-12-11
updated: 2026-12-11
source: [raw/diagramas/, raw/politicas/]
tags: [pendencia, c15]
---

# C15 — Nomes lógicos e físicos

> Registro histórico/documental. Esta página não representa uma pendência ativa nem uma tarefa obrigatória de implementação.

- **Tipo:** Contradição
- **Situação:** registro histórico; não é pendência ativa

## Descrição
Os nomes nos diagramas diferem dos nomes no banco.

## Versão A
Diagramas: `Consulta`, `utiliza`, `idPaciente`, "Recpcionista", todas as colunas `INT`.

## Versão B
Físico: `consultas`, `consulta_equipamento`, `id_paciente`, `pacientes`.

## Páginas afetadas
[Políticas de acesso](../../politicas/visao-geral.md), [Diagramas MER](../../entidades/diagramas-mer.md)

## Próximo passo
Para o código valem os nomes físicos; atualizar os diagramas quando possível.

## Fontes
[Diagramas MER](../../entidades/diagramas-mer.md) · [Políticas SQL](../../../raw/politicas)
