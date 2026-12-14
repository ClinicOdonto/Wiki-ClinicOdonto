---
title: "Consultar agenda de atendimento"
type: caso-de-uso
status: rascunho
created: 2026-12-11
updated: 2026-12-11
source: [raw/diagramas/diagrama-casos-de-uso.png]
tags: [caso-de-uso, consultar-agenda-de-atendimento]
---

# Consultar agenda de atendimento

- **Ator:** Recepcionista e Dentista
- **Origem:** diagrama de casos de uso ([Diagramas UML](../fontes/diagramas-uml.md))

## Descrição
Mostra as consultas marcadas por data. O dentista vê só a própria agenda. [confirmado]

## Fluxo
Fluxo detalhado não documentado nas fontes. [pendente]

## Entidades envolvidas
[Consulta](../entidades/consulta.md), [Dentista](../entidades/dentista.md)

## Regras de negócio
[RN07](../regras-de-negocio/rn07-dentista-acessa-so-o-que-e-seu.md), [RN08](../regras-de-negocio/rn08-recepcionista-administra-cadastros-e-agenda.md)

## Permissões no banco (RLS)
A recepcionista lê todas as consultas; o dentista lê as próprias: [`consultas`](../politicas/consultas.md).

## Pendências
nenhuma

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md) · [Políticas de acesso](../politicas/visao-geral.md)
