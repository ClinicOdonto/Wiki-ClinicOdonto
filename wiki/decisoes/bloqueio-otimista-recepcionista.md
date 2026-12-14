---
title: "Registro — Bloqueio otimista em Recepcionista"
type: decisao
status: em-revisao
created: 2026-12-11
updated: 2026-12-13
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf, projeto ClinicaOdontologica.zip]
tags: [concorrencia, jpa, http-409]
---

# Registro — Bloqueio otimista em Recepcionista

- **Status:** descrito como implementado no Lab 06; código atual contém a pendência P09.
- **Data de referência:** 04/11/2026.
- **Responsável no relatório:** Isabel.

## Contexto

Duas pessoas podem editar o mesmo recepcionista ao mesmo tempo. Sem controle de versão, uma atualização poderia sobrescrever a outra.

## Implementação descrita no relatório

`@Version` na entidade e `GlobalExceptionHandler` para responder HTTP 409 quando ocorre conflito de atualização.

## Comparação com o código enviado

O campo `versao` está anotado com `@Version`, e o tratador global mapeia `OptimisticLockingFailureException` para HTTP 409. Entretanto, `Recepcionista.getVersion()` está declarado sem retorno, enquanto o serviço depende desse método na comparação de versões. A implementação não deve ser considerada operacional até resolver [P09](../pendencias/p09-getversion-da-recepcionista.md) e validar compilação/testes.

## Consequências esperadas

Quando funcional, a segunda atualização concorrente deve ser rejeitada e o cliente deve recarregar os dados antes de tentar novamente. Essa consequência é a intenção descrita no relatório; não foi validada em execução nesta revisão.

## Evidências

[Relatório — Lab 06](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf) e arquivos do pacote `Recepcionista`.
