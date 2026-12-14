---
title: "RN01 — CPF único de paciente"
type: regra-de-negocio
status: rascunho
created: 2026-12-11
updated: 2026-12-11
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/]
tags: [regra-de-negocio, rn01]
---

# RN01 — CPF único de paciente

## Enunciado
Não é permitido cadastrar dois pacientes com o mesmo CPF.

## Evidência
Diagrama de sequência de cadastro de paciente: se o CPF já existe, o cadastro falha. [confirmado]

## Onde se aplica
[Paciente](../entidades/paciente.md); caso de uso [Cadastrar paciente](../casos-de-uso/cadastrar-paciente.md).

## Como é garantida
Validação no serviço de pacientes, antes de gravar. Restrição de unicidade no banco: [pendente]. Para dentistas e recepcionistas a regra não aparece nas fontes ingeridas. [pendente]

## Pendências
nenhuma

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md) · [Minimundo](../../raw/dominio/minimundo.md) · [Políticas de acesso](../politicas/visao-geral.md)
