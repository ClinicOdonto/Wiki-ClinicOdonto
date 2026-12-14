---
title: "Arquitetura backend do ClinicOdonto"
type: sintese
status: em-revisao
created: 2026-12-11
updated: 2026-12-13
source: [projeto ClinicaOdontologica.zip]
tags: [backend, java, spring-boot, maven, arquitetura, api]
---

# Arquitetura backend

Esta página descreve o conteúdo do ZIP da aplicação recebido em 13/12/2026. A análise foi estática: não foram executados build, testes, aplicação nem conexões a serviços externos.

## Tecnologias identificadas

| Tecnologia | Evidência no projeto |
|---|---|
| Java | `java.version` definido como 25 no `pom.xml` |
| Spring Boot | parent Maven 4.1.0 |
| Maven | `pom.xml` e Maven Wrapper |
| Spring Web MVC | controladores REST |
| Spring Data JPA / Hibernate | entidades JPA e repositórios |
| PostgreSQL | driver JDBC e configuração datasource por variáveis de ambiente |
| Flyway | dependências e diretório de migrações |
| Spring Security OAuth2 Resource Server | validação de JWT |
| Caffeine | dependência e `CacheConfig` |
| Redis | dependência, propriedades e classe `RedisConfig` não registrada como configuração Spring no código analisado |
| AWS SDK S3 | versão 2.35.4, usado para acessar Supabase Storage |
| Lombok | getters/setters e construtores em entidades |

## Organização do código

Pacote-base: `com.example.ClinicaOdontologica`.

| Pacote | Responsabilidade observada |
|---|---|
| `Paciente` | entidade, DTOs, serviço, repositório e controlador de pacientes |
| `Dentista` | entidade, DTOs, serviço, repositório e controlador |
| `Recepcionista` | entidade, serviço, repositório, controlador, cache Caffeine e tratamento de conflito otimista |
| `Consulta` | entidade, serviço, repositório e controlador |
| `Pagamento` | entidade, serviço, repositório e controlador |
| `Prontuario` | entidade, serviço, repositório e controlador |
| `Documento` | entidade, serviço, repositório e controlador de metadados/upload associado |
| `Storage` | configuração S3, serviço de armazenamento e controlador de upload direto |
| `Equipamento`, `Categoria`, `Especialidade` | cadastros com entidade, serviço, repositório e controlador |
| `model`, `repository`, `service`, `controller` | associação entre consulta e equipamento |
| `config` | segurança JWT e classe de configuração Redis declarada |

A separação Controller–Service–Repository aparece na maior parte dos módulos. A associação consulta–equipamento utiliza pacotes genéricos (`model`, `repository`, `service`, `controller`), enquanto os demais módulos usam pacotes por domínio.

## Configuração da aplicação

`application.properties` define:
- datasource por `DB_URL`, `DB_USERNAME` e `DB_PASSWORD`;
- `spring.jpa.hibernate.ddl-auto=update`;
- exibição e formatação do SQL;
- `spring.jpa.open-in-view=false`;
- `spring.flyway.baseline-on-migrate=true`;
- Redis em `localhost:6379`;
- `spring.cache.type=caffeine`;
- parâmetros S3 do Supabase por variáveis de ambiente;
- bucket `clinicodonto-documentos`.

Não há valores de credenciais no arquivo de propriedades. Os valores sensíveis são esperados por variáveis de ambiente; não registrar segredos na Wiki.

## Segurança HTTP

`SecurityConfig` configura:
- aplicação sem sessão (`STATELESS`);
- CSRF desabilitado;
- validação JWT como OAuth2 Resource Server;
- emissor e JWKS do Supabase Auth;
- `anyRequest().authenticated()`: todas as requisições precisam estar autenticadas.

Não foram localizadas regras de autorização por papel/perfil (`hasRole`, `hasAuthority`) associando operações a recepcionista ou dentista. Portanto, autenticação JWT está configurada, mas autorização funcional por perfil não está demonstrada no backend.

## Endpoints encontrados

| Recurso | Rotas e operações |
|---|---|
| Pacientes | `POST /pacientes`; `GET /pacientes`; `GET /pacientes/{nome}` |
| Dentistas | `POST /dentistas`; `GET /dentistas`; `GET /dentistas/{id}` |
| Recepcionistas | `POST`, `GET`, `GET /{id}`, `PUT /{id}`, `DELETE /{id}` em `/recepcionistas` |
| Consultas | `POST /consultas`; `GET /consultas`; `GET /consultas/{id}` |
| Pagamentos | `POST /pagamentos`; `GET /pagamentos`; `GET /pagamentos/{id}` |
| Prontuários | `POST /prontuarios`; `GET /prontuarios`; `GET /prontuarios/{id}` |
| Equipamentos | `POST /equipamentos`; `GET /equipamentos`; `GET /equipamentos/{id}` |
| Categorias | `POST /categorias-equipamentos`; `GET` da coleção e por ID |
| Especialidades | `POST /especialidades`; `GET` da coleção e por ID |
| Consulta–equipamento | `POST /consultas-equipamentos`; `GET` da coleção e `GET /{idConsulta}/{idEquipamento}` |
| Documento associado | `POST /api/documentos/upload` |
| Upload direto S3 | `POST /api/documentos/upload/upload` |

As rotas são a composição dos mapeamentos encontrados nos controladores e estão sujeitas à autenticação global.

## Cache: estado observado

- `Recepcionista/CacheConfig.java` é configuração Spring e declara `CaffeineCacheManager` para `recepcionistas`, com expiração após 5 minutos e limite de 100 entradas.
- `application.properties` define `spring.cache.type=caffeine`.
- `RecepcionistaService` aplica cache a listagem e busca por ID e invalida em criação, atualização e exclusão. O controlador também possui anotações de cache.
- Serviços de categoria, especialidade e equipamento também contêm anotações de cache.
- `config/RedisConfig.java` declara `RedisCacheManager` com TTL de 10 minutos, mas a classe não possui `@Configuration` nem outro registro explícito localizado.
- `CacheErrorConfig` registra mensagens que citam Redis indisponível; as mensagens não comprovam Redis ativo.

Conclusão estática: a configuração seleciona Caffeine. Não é correto descrever Redis como ativo apenas porque existe dependência e classe de configuração. Ver [P08](../pendencias/p08-cache-redis-na-configuracao-atual.md).

## Concorrência otimista

A entidade `Recepcionista` possui campo `versao` com `@Version`; `GlobalExceptionHandler` trata `OptimisticLockingFailureException` e retorna HTTP 409. Porém, `Recepcionista.getVersion()` está declarado sem retorno, e o serviço depende dele. A funcionalidade não deve ser considerada operacional até resolver [P09](../pendencias/p09-getversion-da-recepcionista.md).

## Persistência e migrações

O Hibernate está configurado com `ddl-auto=update`. Flyway está nas dependências e `baseline-on-migrate=true`; existe `db/migration/V1_create_tables.sql`, mas está vazio no ZIP analisado. A estratégia de evolução do schema precisa ser definida; ver [P07](../pendencias/p07-estrategia-de-schema-e-flyway.md).

## Testes presentes

Há arquivos de teste para:
- inicialização/contexto da aplicação;
- integração com Redis e cache de categoria;
- cache de categoria, especialidade e equipamento;
- serialização de equipamento;
- integração/conexão e upload com Supabase S3.

A existência dos arquivos não significa que tenham sido executados ou aprovados nesta revisão.

## Limites da análise

A revisão foi baseada nos arquivos do ZIP. Não foram acessados ambientes Supabase/Redis, variáveis de ambiente, banco remoto, Postman ou serviços externos. Não foi executado build nem suíte de testes. As pendências estáticas estão em [Pendências](../pendencias/visao-geral.md).
