---
title: "Cadastrar paciente"
type: caso-de-uso
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/diagramas/diagrama-sequencia-cadastro-paciente.png]
tags: [caso-de-uso, paciente]
---

# Cadastrar paciente

- **Ator:** Recepcionista (o diagrama de sequência usa "Recepcionista/Administradora", ver [C08](../historico/questoes-documentais/c08-administrador-como-ator.md))
- **Origem:** diagrama de sequência; **não consta** do diagrama de casos de uso ([P06](../historico/questoes-documentais/p06-casos-de-uso-fora-do-diagrama.md))

## Descrição
Cadastra um novo paciente, impedindo CPF duplicado. [confirmado]

## Fluxo
1. A recepcionista solicita o cadastro; a interface envia os dados ao controlador, que pede a validação ao serviço.
2. **CPF já cadastrado:** o serviço falha e a interface exibe "CPF já cadastrado. O paciente não pode ser cadastrado novamente".
3. **CPF disponível e dados válidos:** o repositório grava no banco e o fluxo confirma "Paciente cadastrado com sucesso".

Fonte: diagrama de sequência de cadastro. [confirmado]

## Entidades envolvidas
[Paciente](../entidades/paciente.md)

## Regras de negócio
[RN01](../regras-de-negocio/rn01-cpf-unico-de-paciente.md)

## Permissões no banco (RLS)
Só a recepcionista insere pacientes: [`pacientes`](../politicas/pacientes.md).

## Pendências
[C08](../historico/questoes-documentais/c08-administrador-como-ator.md), [P06](../historico/questoes-documentais/p06-casos-de-uso-fora-do-diagrama.md)

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md)
