---
title: "RN07 — Dentista acessa só o que é seu"
type: regra-de-negocio
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/]
tags: [regra-de-negocio, rn07]
---

# RN07 — Dentista acessa só o que é seu

## Enunciado
O dentista acessa somente o que é seu: pacientes que atende, consultas próprias, pagamentos e documentos desses pacientes.

## Evidência
Políticas de `pacientes`, `consultas`, `pagamento`, `prontuario`, `documentos` e `consulta_equipamento`. "Atende" significa ter qualquer consulta com o paciente, sem filtro de status. [confirmado]

## Onde se aplica
[Paciente](../entidades/paciente.md), [Consulta](../entidades/consulta.md), [Pagamento](../entidades/pagamento.md), [Prontuário](../entidades/prontuario.md), [Documento](../entidades/documento.md).

## Como é garantida
Políticas RLS; depende de `auth_dentista_id()` e de o RLS estar ativo ([P04](../pendencias/p04-rls-ativo-e-conexao-do-backend.md)).

## Pendências
[P04](../pendencias/p04-rls-ativo-e-conexao-do-backend.md)

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md) · [Minimundo](../../raw/dominio/minimundo.md) · [Políticas de acesso](../politicas/visao-geral.md)
