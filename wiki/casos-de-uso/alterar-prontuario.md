---
title: "Alterar prontuário"
type: caso-de-uso
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/diagramas/diagrama-casos-de-uso.png]
tags: [caso-de-uso, alterar-prontuario]
---

# Alterar prontuário

- **Ator:** Dentista
- **Origem:** diagrama de casos de uso ([Diagramas UML](../fontes/diagramas-uml.md))

## Descrição
Altera um registro existente do prontuário. [confirmado]

## Fluxo
Fluxo detalhado não documentado nas fontes. [pendente]

## Entidades envolvidas
[Prontuário](../entidades/prontuario.md)

## Regras de negócio
[RN06](../regras-de-negocio/rn06-so-o-dentista-escreve-no-prontuario.md), [RN07](../regras-de-negocio/rn07-dentista-acessa-so-o-que-e-seu.md)

## Permissões no banco (RLS)
Só o dentista atualiza; ninguém exclui: [`prontuario`](../politicas/prontuario.md).

## Pendências
C04 (múltiplos registros por paciente confirmados no Minimundo e em [Diagramas MER](../entidades/diagramas-mer.md))

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md) · [Políticas de acesso](../politicas/visao-geral.md)
