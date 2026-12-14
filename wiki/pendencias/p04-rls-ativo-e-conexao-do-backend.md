---
title: "P04 — Segurança, RLS e autorização por perfil"
type: pendencia
status: em-revisao
created: 2026-12-11
updated: 2026-12-13
source: [raw/politicas/, raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf, projeto ClinicaOdontologica.zip]
tags: [pendencia, p04, rls, seguranca]
---

# P04 — Segurança, RLS e autorização por perfil

- **Tipo:** Pergunta técnica em aberto
- **Situação:** aberta

## Descrição

Concluir a validação da segurança de ponta a ponta: ativação do RLS, aplicação das políticas nas requisições do backend e autorização por perfil. Isso inclui definir quem pode utilizar `POST /recepcionistas`, pois o endpoint existe e exige JWT, mas a configuração examinada não restringe a operação a um perfil específico.

## Evidências nas fontes SQL

Os scripts em `raw/politicas/` definem políticas para o papel `authenticated`, mas os arquivos fornecidos não incluem todas as evidências necessárias para comprovar a ativação do RLS e a definição das funções auxiliares.

## Evidências no backend atual

- `SecurityConfig` valida JWT do Supabase e exige autenticação em todas as rotas.
- O datasource JDBC usa `DB_URL`, `DB_USERNAME` e `DB_PASSWORD`.
- Não foi encontrada configuração que propague o JWT do usuário para a sessão/conexão PostgreSQL.
- Os controladores não apresentam autorização por perfil; a regra visível é `anyRequest().authenticated()`.

A autenticação no Spring não comprova que o PostgreSQL execute as consultas com a identidade do usuário final. A conexão pode operar com uma credencial de banco própria da aplicação, cenário em que o comportamento das políticas depende do papel e da configuração efetiva dessa conexão.

## O que falta confirmar e evoluir

1. Se `ENABLE ROW LEVEL SECURITY` foi aplicado às tabelas.
2. Se as funções usadas pelas políticas existem no banco remoto e correspondem aos scripts.
3. Qual usuário/role PostgreSQL é usado pelo backend.
4. Se o JWT do usuário é propagado para o banco, ou se há outra estratégia de autorização.
5. Se os acessos por recepcionista e dentista produzem os resultados previstos nas políticas.
6. Qual perfil pode cadastrar recepcionistas e como essa permissão será aplicada no backend e no banco.

## Próximo passo

Conferir o DDL e as funções no ambiente Supabase e testar a conexão real do backend com usuários de perfis distintos. Não foram feitas consultas nem alterações no banco durante esta revisão.

## Escopo da melhoria

Esta pendência reúne a antiga questão sobre quem pode cadastrar recepcionistas (P05), evitando manter duas tarefas sobrepostas.

## Páginas relacionadas

[Políticas de acesso](../politicas/visao-geral.md) · [Atores](../atores/visao-geral.md) · [Segurança backend](../sinteses/arquitetura-backend.md)

## Fontes

[Políticas SQL](../../raw/politicas/) · Projeto: `config/SecurityConfig.java` e `application.properties`.
