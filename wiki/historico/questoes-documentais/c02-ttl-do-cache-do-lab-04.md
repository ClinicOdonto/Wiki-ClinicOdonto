---
title: "C02 — TTL do cache no Lab 04"
type: registro
status: resolvida
created: 2026-12-11
updated: 2026-12-13
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf, projeto ClinicaOdontologica.zip]
tags: [pendencia, c02, cache]
---

# C02 — TTL do cache no Lab 04

> Registro histórico/documental. Esta página não representa uma pendência ativa nem uma tarefa obrigatória de implementação.

- **Tipo:** Contradição entre relatório e configuração atual
- **Situação:** parcialmente esclarecida; histórico do laboratório ainda não comprovado pelo código atual

## O que diz o relatório

- Resumo do Lab 04: TTL de **5 minutos**.
- Lista de atividades do Lab 04: TTL de **10 minutos**.
- Resultado do Lab 06: Redis com TTL de **10 minutos**.

## O que consta no ZIP atual

- `Recepcionista/CacheConfig.java` declara Caffeine com expiração após **5 minutos** para o cache `recepcionistas`.
- `config/RedisConfig.java` declara Redis com TTL de **10 minutos**, mas a classe não está anotada como configuração Spring nem há registro explícito localizado.
- `application.properties` seleciona `spring.cache.type=caffeine`.

## Conclusão

O código atual confirma dois valores em configurações distintas, mas a configuração explicitamente ativada aponta para Caffeine. Isso não permite afirmar que o Redis com TTL de 10 minutos tenha sido efetivamente utilizado no Lab 04, nem reconstruir com certeza a configuração histórica daquela aula.

## Próximo passo

Se for necessário registrar o comportamento histórico exato do Lab 04, consultar o commit/versão do código utilizado naquela data. Para o estado atual do ZIP, consultar [P08](../../pendencias/p08-cache-redis-na-configuracao-atual.md).

## Fontes

[Relatório dos laboratórios](../../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf) e arquivos de configuração do projeto Java.
