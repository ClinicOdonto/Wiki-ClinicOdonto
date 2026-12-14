---
title: "Consultar histórico odontológico"
type: caso-de-uso
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/diagramas/diagrama-casos-de-uso.png]
tags: [caso-de-uso, consultar-historico-odontologico]
---

# Consultar histórico odontológico

- **Ator:** Dentista
- **Origem:** diagrama de casos de uso ([Diagramas UML](../fontes/diagramas-uml.md))

## Descrição
Mostra o histórico de registros do prontuário de um paciente. [confirmado]

## Fluxo
Fluxo detalhado não documentado nas fontes. [pendente]

## Entidades envolvidas
[Prontuário](../entidades/prontuario.md), [Paciente](../entidades/paciente.md)

## Regras de negócio
[RN07](../regras-de-negocio/rn07-dentista-acessa-so-o-que-e-seu.md)

## Permissões no banco (RLS)
O dentista lê prontuários dos pacientes que atende: [`prontuario`](../politicas/prontuario.md).

## Pendências
C04 (múltiplos registros por paciente confirmados no Minimundo e em [Diagramas MER](../entidades/diagramas-mer.md))

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md) · [Políticas de acesso](../politicas/visao-geral.md)
