---
title: "Laboratório 6 — CAP, ACID e BASE"
type: laboratorio
status: em-revisao
created: 2026-12-11
updated: 2026-12-13
date: 2026-11-04
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf, projeto ClinicaOdontologica.zip]
tags: [laboratorio, cap, acid, base, bloqueio-otimista, cache]
---

# Laboratório 6 — CAP, ACID e BASE

**Data:** 04/11/2026

**Neste laboratório:**
- [CAP, ACID e BASE](../sinteses/cap-acid-base.md)
- [Controle de concorrência otimista](../sinteses/concorrencia-otimista.md)
- [Registro de bloqueio otimista em Recepcionista](../decisoes/bloqueio-otimista-recepcionista.md)

## Tema e objetivos

Conceitos de **CAP, ACID e BASE** aplicados à consistência, disponibilidade, tolerância a falhas e propriedades das transações. **[confirmado pelo relatório]**

## Atividades descritas no relatório

- Bloqueio otimista em `Recepcionista` com `@Version`.
- Tratamento de conflito por `GlobalExceptionHandler`, com HTTP 409.
- Cache no `GET /recepcionistas`, com expiração e limite de armazenamento.
- Invalidação após cadastro de novos recepcionistas.
- Testes das implementações e endpoints.

O relatório diverge no resultado ao mencionar Redis com TTL de 10 minutos e invalidação em criação, atualização e exclusão. A lista de atividades cita Caffeine. Essa divergência é apenas histórica e não constitui uma tarefa de implementação. O código atual e suas configurações são descritos em [Cache-Aside](../sinteses/cache-aside.md).

## Comparação com o código do ZIP atual

- O cache configurado explicitamente para `recepcionistas` é Caffeine, com TTL de 5 minutos e máximo de 100 entradas.
- O serviço aplica invalidação em criação, atualização e exclusão.
- `RedisConfig` declara um `RedisCacheManager` com TTL de 10 minutos, mas a classe não está registrada como configuração Spring no código analisado. `application.properties` define `spring.cache.type=caffeine`.
- O campo `@Version` e o tratador HTTP 409 existem, mas o getter `getVersion()` está sem retorno. Ver [P09](../pendencias/p09-getversion-da-recepcionista.md).

## Evidências e resultados

O relatório descreve a intenção de evitar conflitos de atualização e reduzir consultas repetidas. A inspeção estática confirma a presença das estruturas correspondentes, mas não comprova que o bloqueio otimista esteja operacional nem que o Redis tenha sido usado no contexto atual. Os testes não foram executados nesta revisão.

## Relação com laboratórios anteriores

Reutiliza a abordagem de cache descrita no [Lab 04](2026-09-23-backend.md) e os conceitos de escalabilidade do [Lab 03](2026-09-09-escalabilidade.md).

## Fontes

[Relatório de laboratório — Lab 06, p. 8–9](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf) e código do pacote `Recepcionista` e das configurações de cache.
