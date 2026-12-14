---
title: "Verificar disponibilidade"
type: caso-de-uso
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/diagramas/diagrama-casos-de-uso.png]
tags: [caso-de-uso, verificar-disponibilidade]
---

# Verificar disponibilidade

- **Ator:** Sistema (caso incluído)
- **Origem:** diagrama de casos de uso e diagrama de sequência ([Diagramas UML](../fontes/diagramas-uml.md))

## Descrição
Confere se o dentista já tem consulta na data e hora pedidas. É incluído por [Cadastrar consulta](cadastrar-consulta.md) e [Reagendar consulta](reagendar-consulta.md). [confirmado]

## Fluxo
O sistema consulta o `ConsultaRepository` pela data e hora do dentista. Se há consulta, responde "o dentista já possui uma consulta agendada nesse horário"; se não, libera o agendamento. [confirmado]

Quais status contam como ocupados (agendada, confirmada) e se a duração entra na conta não está documentado. [pendente]

## Entidades envolvidas
[Consulta](../entidades/consulta.md), [Dentista](../entidades/dentista.md)

## Regras de negócio
[RN02](../regras-de-negocio/rn02-sem-conflito-de-horario-do-dentista.md)

## Permissões no banco (RLS)
Regra aplicada no backend; as políticas RLS não impedem conflitos de horário.

## Pendências
[P01](../pendencias/p01-quem-confirma-a-consulta.md)

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md) · [Políticas de acesso](../politicas/visao-geral.md)
