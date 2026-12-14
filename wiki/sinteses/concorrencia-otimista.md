---
title: "Controle de concorrência otimista"
type: sintese
status: em-revisao
created: 2026-12-11
updated: 2026-12-13
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf, projeto ClinicaOdontologica.zip]
tags: [concorrencia, jpa, version, http-409]
---

# Controle de concorrência otimista

## Definição

Estratégia em que cada registro mantém uma versão. Na atualização, a gravação deve falhar se outro processo já tiver alterado o registro desde a leitura.

## O que o relatório do Lab 06 descreve

- `@Version` na entidade `Recepcionista`.
- Tratamento de conflitos por `GlobalExceptionHandler`, com resposta HTTP 409 (Conflict).
- Objetivo de evitar que uma atualização posterior sobrescreva silenciosamente uma atualização concorrente.

## O que o código atual contém

- `Recepcionista` declara o campo `versao` com `@Version`.
- `GlobalExceptionHandler` trata `OptimisticLockingFailureException` e retorna HTTP 409.
- `RecepcionistaService.atualizar` compara `existente.getVersion()` com `dados.getVersion()`.
- Porém, o método `getVersion()` declarado na entidade possui corpo vazio e não retorna valor. A implementação atual, portanto, não permite confirmar que o controle de versão esteja funcional e contém uma inconsistência de compilação registrada em [P09](../pendencias/p09-getversion-da-recepcionista.md).

## Conclusão

O mecanismo está representado no código (campo `@Version`, comparação e tratador HTTP 409), mas a implementação enviada tem um bloqueio no getter. A Wiki não deve afirmar que o fluxo está operacional até que a pendência seja resolvida e a compilação/testes sejam validados.

## Fontes

[Relatório — Lab 06](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf), `Recepcionista.java`, `RecepcionistaService.java` e `GlobalExceptionHandler.java`.
