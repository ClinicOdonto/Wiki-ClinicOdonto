---
title: "Reagendar consulta"
type: caso-de-uso
status: rascunho
created: 2026-12-11
updated: 2026-12-11
source: [raw/diagramas/diagrama-casos-de-uso.png]
tags: [caso-de-uso, reagendar-consulta]
---

# Reagendar consulta

- **Ator:** Recepcionista
- **Origem:** diagrama de casos de uso ([Diagramas UML](../fontes/diagramas-uml.md))

## Descrição
Muda data ou horário de uma consulta; inclui [Verificar disponibilidade](verificar-disponibilidade.md). [confirmado]

## Fluxo
Fluxo detalhado não documentado nas fontes. [pendente]

## Entidades envolvidas
[Consulta](../entidades/consulta.md), [Dentista](../entidades/dentista.md)

## Regras de negócio
[RN02](../regras-de-negocio/rn02-sem-conflito-de-horario-do-dentista.md), [RN11](../regras-de-negocio/rn11-horario-indisponivel.md)

## Permissões no banco (RLS)
Atualização de consultas: [`consultas`](../politicas/consultas.md). O dentista também pode atualizar as próprias consultas pela política [inferido].

## Pendências
nenhuma

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md) · [Políticas de acesso](../politicas/visao-geral.md)
