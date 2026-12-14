---
title: "P08 — Decisão sobre a tecnologia de cache"
type: pendencia
status: em-revisao
created: 2026-12-13
updated: 2026-12-13
source: [projeto ClinicaOdontologica.zip]
tags: [pendencia, cache, redis, caffeine]
---

# P08 — Decisão sobre a tecnologia de cache

- **Tipo:** Decisão técnica para evolução
- **Situação:** depende da intenção arquitetural da equipe

## Evidências no projeto enviado

- `pom.xml` inclui `spring-boot-starter-data-redis` e `spring-boot-starter-cache`.
- `application.properties` informa `spring.data.redis.host=localhost`, `spring.data.redis.port=6379` e `spring.cache.type=caffeine`.
- `Recepcionista/CacheConfig.java` é uma classe de configuração Spring (`@Configuration`, `@EnableCaching`) e declara um `CaffeineCacheManager` para `recepcionistas`, com expiração após 5 minutos e limite de 100 entradas.
- `config/RedisConfig.java` declara um método `@Bean` que cria `RedisCacheManager` com TTL de 10 minutos, mas a classe não possui `@Configuration`, `@Component` nem registro explícito localizado no projeto.
- Os serviços de categoria, especialidade e equipamento usam anotações de cache, mas a presença dessas anotações não comprova uso de Redis.

## Conclusão da inspeção estática

No estado dos arquivos enviados, a configuração global seleciona Caffeine. O cache de recepcionistas usa Caffeine com TTL de 5 minutos; a classe `RedisConfig` declara um `RedisCacheManager` com TTL de 10 minutos, mas não possui `@Configuration` nem outro registro explícito localizado. Isso descreve o estado estático do ZIP, mas não significa que Redis precise ser ativado: Caffeine pode ser mantido se atender aos requisitos atuais.

Não foi executada a aplicação nem inspecionado o contexto Spring em runtime. Por isso, a conclusão é sobre o código/configuração estática do ZIP, não sobre um ambiente remoto ou outra versão implantada.

## Melhoria proposta

A equipe deve escolher entre manter Caffeine como solução de cache ou concluir a ativação do Redis, caso a persistência compartilhada entre instâncias seja um requisito. Depois da decisão, alinhar configuração, propriedades, mensagens de erro e testes. Se Caffeine atender ao projeto, a ausência de Redis ativo não precisa ser tratada como defeito nem gerar trabalho adicional.

## Fonte

`pom.xml`, `src/main/resources/application.properties`, `src/main/java/.../config/RedisConfig.java`, `src/main/java/.../Recepcionista/CacheConfig.java`, `CacheErrorConfig.java` e serviços que usam `@Cacheable`/`@CacheEvict`.
