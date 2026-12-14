---
title: "C03 — Cache da listagem de recepcionistas"
type: registro
status: resolvida
created: 2026-12-11
updated: 2026-12-13
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf, projeto ClinicaOdontologica.zip]
tags: [pendencia, c03, cache]
---

# C03 — Cache da listagem de recepcionistas

> Registro histórico/documental. Esta página não representa uma pendência ativa nem uma tarefa obrigatória de implementação.

- **Tipo:** Contradição entre relatório e código atual
- **Situação:** resolvida para o estado atual do ZIP; divergência histórica preservada

## Divergência do relatório

A lista de atividades do Lab 06 menciona Caffeine e invalidação após cadastro. O resultado do mesmo laboratório menciona Redis, TTL de 10 minutos e invalidação em criação, atualização e exclusão.

## O que o código atual demonstra

- `Recepcionista/CacheConfig.java` declara `CaffeineCacheManager` para `recepcionistas`, com TTL de 5 minutos e máximo de 100 entradas.
- `application.properties` define `spring.cache.type=caffeine`.
- `RecepcionistaService` usa `@Cacheable` para listagem e busca por ID, e `@CacheEvict` em criação, atualização e exclusão.
- `RecepcionistaController` também contém anotações de cache nas operações de criação, listagem, atualização e exclusão.
- `RedisConfig` declara um `RedisCacheManager`, mas não está registrada como configuração Spring no código analisado.

## Conclusão

Para o estado atual do projeto enviado, a tecnologia configurada é **Caffeine**, não Redis. A invalidação está prevista no serviço para criação, atualização e exclusão. A configuração Redis declarada não comprova uso efetivo. Portanto, a dúvida sobre qual tecnologia o código atual seleciona está resolvida; a diferença entre o relatório e o estado histórico do laboratório permanece como registro documental.

Ver [P08](../../pendencias/p08-cache-redis-na-configuracao-atual.md) para a inconsistência de ativação do Redis.

## Fontes

[Relatório dos laboratórios](../../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf), `Recepcionista/CacheConfig.java`, `Recepcionista/RecepcionistaService.java`, `Recepcionista/RecepcionistaController.java` e `application.properties`.
