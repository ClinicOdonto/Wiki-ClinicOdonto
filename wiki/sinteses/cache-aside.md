---
title: "Cache no ClinicOdonto: Caffeine e Redis declarado"
type: sintese
status: em-revisao
created: 2026-12-11
updated: 2026-12-13
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf, projeto ClinicaOdontologica.zip]
tags: [cache, redis, caffeine, desempenho]
---

# Cache no ClinicOdonto

## Conceito

No padrão Cache-Aside, a aplicação consulta o cache antes do banco. Em caso de *miss*, busca o dado na persistência e o coloca no cache. Nas operações de escrita, invalida as entradas relacionadas para reduzir a chance de servir dados antigos.

## Histórico dos laboratórios

- **Lab 04 (23/09/2026):** o relatório descreve Cache-Aside com Redis em `CategoriaEquip`, depois expandido para especialidades e equipamentos, com serialização JSON e invalidação após escrita.
- **Lab 06 (04/11/2026):** o relatório contém divergência: a lista de atividades cita Caffeine; o resultado descreve Redis, TTL de 10 minutos e invalidação em criação, atualização e exclusão. A divergência é apenas histórica e não constitui uma pendência ativa.
- O relatório do Lab 04 também apresenta TTL de 5 minutos no resumo e 10 minutos nas atividades. A diferença de TTL no relatório é histórica e não constitui uma pendência ativa.

## Estado do código no ZIP atual

- `application.properties` seleciona `spring.cache.type=caffeine`.
- `Recepcionista/CacheConfig.java` declara um `CaffeineCacheManager` com TTL de 5 minutos e limite de 100 entradas.
- `RecepcionistaService` aplica `@Cacheable` em listagem e busca por ID e `@CacheEvict` em criação, atualização e exclusão.
- `RecepcionistaController` também declara anotações de cache nas operações de coleção.
- `CategoriaEquipService`, `EspecialidadeService` e `EquipamentoService` contêm anotações de cache.
- `config/RedisConfig.java` declara `RedisCacheManager` com TTL de 10 minutos, mas a classe não está anotada com `@Configuration` nem foi localizado registro explícito. Portanto, não se deve descrever Redis como ativo no contexto atual apenas com base nessa classe.
- `CacheErrorConfig` registra mensagens que citam Redis indisponível; essas mensagens não comprovam que Redis esteja no caminho ativo do cache.

## Conclusão

Para o código/configuração entregue, Caffeine é a opção selecionada explicitamente. Redis está presente como dependência, propriedades e classe de configuração não registrada. A confirmação definitiva do gerenciador em execução exigiria iniciar a aplicação e inspecionar o contexto, o que não foi feito.

## Fontes

Relatório dos laboratórios e `application.properties`, `config/RedisConfig.java`, `Recepcionista/CacheConfig.java`, `Recepcionista/RecepcionistaService.java`, `Recepcionista/RecepcionistaController.java`, `CacheErrorConfig.java` e serviços de categoria, especialidade e equipamento.
