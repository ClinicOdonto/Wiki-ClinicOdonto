---
title: "Registro histórico — Cache-Aside com Redis"
type: decisao
status: em-revisao
created: 2026-12-11
updated: 2026-12-13
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf, projeto ClinicaOdontologica.zip]
tags: [redis, cache, caffeine, spring-boot]
---

# Registro histórico — Cache-Aside com Redis

- **Status:** implementação com Redis descrita nos relatórios; configuração do ZIP atual seleciona Caffeine.
- **Data de referência:** 23/09/2026 (Lab 04).
- **Responsáveis no relatório:** Isabel (início em `CategoriaEquip`) e Camila (configuração, TTL, expansão e testes).

## Contexto

Reduzir consultas repetidas ao banco nos serviços de leitura frequente.

## O que o relatório registra

Cache-Aside com Redis, serialização JSON, cache por ID e listagem, invalidação após operações de escrita e testes automatizados. O relatório diverge sobre o TTL (5 ou 10 minutos); ver [C02](../historico/questoes-documentais/c02-ttl-do-cache-do-lab-04.md).

## Comparação com o código enviado

O `application.properties` seleciona Caffeine. `Recepcionista/CacheConfig.java` declara Caffeine com TTL de 5 minutos. `config/RedisConfig.java` declara Redis com TTL de 10 minutos, mas não está registrada como configuração Spring no código analisado. Assim, esta página deve ser lida como registro da atividade acadêmica/histórica, não como confirmação de que Redis esteja ativo na versão atual.

Ver [P08](../pendencias/p08-cache-redis-na-configuracao-atual.md) para a configuração que precisa ser alinhada.

## Consequências conceituais

Um cache pode servir temporariamente dados desatualizados até expiração ou invalidação. O comportamento efetivo depende do gerenciador carregado e das anotações aplicadas.

## Evidências

[Relatório — Labs 04 e 06](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf) e configurações do projeto Java.
