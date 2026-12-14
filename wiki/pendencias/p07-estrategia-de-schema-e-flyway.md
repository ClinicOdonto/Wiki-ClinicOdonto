---
title: "P07 — Estratégia de schema e Flyway"
type: pendencia
status: em-revisao
created: 2026-12-13
updated: 2026-12-13
source: [projeto ClinicaOdontologica.zip]
tags: [pendencia, banco-de-dados, flyway, jpa]
---

# P07 — Estratégia de schema e Flyway

- **Tipo:** Melhoria de manutenção e evolução do banco
- **Situação:** recomendação futura; não bloqueia o funcionamento atual

## Evidências no projeto enviado

- `pom.xml` inclui dependências do Flyway, inclusive suporte a PostgreSQL.
- `application.properties` define `spring.flyway.baseline-on-migrate=true`.
- O mesmo arquivo define `spring.jpa.hibernate.ddl-auto=update`.
- Existe `src/main/resources/db/migration/V1_create_tables.sql`, mas o arquivo está vazio no ZIP recebido.

## Benefício de uma melhoria

Uma estratégia explícita de versionamento do schema facilita reproduzir ambientes, revisar alterações e manter o banco consistente entre desenvolvimento, teste e produção. O ZIP mostra Flyway incluído, V1 vazia e Hibernate com `ddl-auto=update`; isso não comprova, por si só, falha operacional no banco atual.

## Melhoria futura

- Se a evolução do schema será controlada pelo Flyway, pelo Hibernate ou por uma estratégia documentada de transição.
- Se a V1 vazia é intencional ou representa uma migração ainda não preenchida.
- Como o schema inicial é provisionado nos ambientes utilizados pela equipe.
- Como evitar divergências entre o schema existente e futuras migrações.

## Limite desta revisão

Nenhuma migração foi criada ou alterada e nenhum banco foi acessado.

## Fonte

`pom.xml`, `src/main/resources/application.properties` e `src/main/resources/db/migration/V1_create_tables.sql`.
