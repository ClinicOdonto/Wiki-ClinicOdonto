---
title: "Banco de dados e segurança no ClinicOdonto"
type: sintese
status: rascunho
created: 2026-12-11
updated: 2026-12-11
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf, raw/politicas/, relato-historico-do-projeto]
tags: [postgresql, supabase, rls, auth, seguranca]
---

# Banco de dados e segurança

## PostgreSQL e Supabase
O PostgreSQL é hospedado no Supabase, que também oferece autenticação e armazenamento. **[confirmado]** (Lab 01). Entre o Lab 02 e o Lab 04 o banco aparece no Neon (**C01**); ver [migração](../decisoes/migracao-neon-supabase.md).

## Autenticação versus autorização
- **Autenticação:** quem é a pessoa. Os scripts usam `auth.uid()` (identidade do Supabase Auth). **[confirmado]**
- **Autorização:** o que ela pode fazer, definido por políticas RLS por tabela. **[confirmado]**

## Row Level Security
- Há políticas `CREATE POLICY ... TO authenticated` para 11 tabelas, com perfis **recepcionista** e **dentista**. Ver [Políticas de acesso (RLS) por tabela](../politicas/visao-geral.md). **[confirmado]**
- Cada dentista só vê e altera dados ligados às próprias consultas; a recepcionista tem acesso administrativo.
- Funções de apoio usadas: `is_recepcionista()`, `is_dentista()`, `auth_dentista_id()`. **[confirmado]** O código das funções e `proteger_usuario_id()` **[pendente]**.
- Configuradas por **Júlia** (Lab 01) e, com Kamilly, no Lab 02. **[confirmado]**

## Cuidados
- Testar cada política com usuários de cada perfil.
- Interface escondida não é segurança no banco.
- Confirmar que o RLS está ativado em cada tabela e se a conexão do backend passa por ele.
- Não guardar segredos na Wiki.

## Fontes
- [Relatório — Labs 01 e 02](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf) · [Políticas SQL](../politicas/visao-geral.md)
- Migração relatada em `src/main/reraw/db/migration/V2__atualiza_politicas_rls_perfis_e_equipamentos.sql` **[pendente]** de inspeção.
