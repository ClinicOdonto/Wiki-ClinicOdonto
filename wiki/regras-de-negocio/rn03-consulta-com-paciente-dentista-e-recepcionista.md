---
title: "RN03 — Consulta com paciente, dentista e recepcionista"
type: regra-de-negocio
status: rascunho
created: 2026-12-11
updated: 2026-12-11
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/]
tags: [regra-de-negocio, rn03]
---

# RN03 — Consulta com paciente, dentista e recepcionista

## Enunciado
Cada consulta tem um único paciente, um único dentista responsável e a recepcionista que a agendou.

## Evidência
Minimundo, MER, relacional e diagrama de classes concordam. [confirmado]

## Onde se aplica
[Consulta](../entidades/consulta.md), [Paciente](../entidades/paciente.md), [Dentista](../entidades/dentista.md), [Recepcionista](../entidades/recepcionista.md).

## Como é garantida
Chaves estrangeiras em `consultas` (`id_paciente`, `id_dentista`) e, no relacional, `idRecepcionista`.

## Pendências
nenhuma

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md) · [Minimundo](../../raw/dominio/minimundo.md) · [Políticas de acesso](../politicas/visao-geral.md)
