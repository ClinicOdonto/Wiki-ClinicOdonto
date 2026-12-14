---
title: "Laboratório 1 — Supabase e políticas de segurança"
type: laboratorio
status: rascunho
created: 2026-12-11
updated: 2026-12-11
date: 2026-08-12
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [laboratorio, supabase, postgresql, politicas]
---

# Laboratório 1 — Supabase e políticas de segurança

**Data:** 12/08/2026

**Neste laboratório:**
- [Banco de dados e segurança](../sinteses/banco-de-dados-e-seguranca.md)
- [Políticas de acesso (RLS)](../politicas/visao-geral.md), com uma página por tabela em `politicas/`
- [Atores](../atores/visao-geral.md)

## Tema e objetivos
- **Título no relatório:** Definição do Projeto e Políticas de Segurança. **[confirmado]**
- **Tema:** criação e configuração inicial do banco de dados com Supabase (PostgreSQL gerenciado). **[confirmado]**
- **Objetivo:** iniciar a estruturação do banco da clínica, definir políticas de uso e segurança e organizar a integração entre os membros da equipe para o desenvolvimento colaborativo. **[confirmado]**

## Fundamentação teórica
Ver [Banco de dados e segurança](../sinteses/banco-de-dados-e-seguranca.md).

## Atividades realizadas
| Atividade | Responsável (conforme o relatório) |
|---|---|
| Criação e configuração do projeto no Supabase | Kamilly |
| Estruturação inicial do banco PostgreSQL | Isabel e Kamilly |
| Configuração das políticas de acesso e segurança | Júlia |
| Definição das permissões de utilização do banco | Júlia |

Todas **[confirmado]** pelo relatório (p. 2).

## Implementação (SQL/código/comandos)
O relatório **não traz SQL nem comandos**. Ele aponta para as políticas em um repositório GitHub (`ClinicOdonto/BDClinicOdonto`, caminho `main/.idea/src`) e para o painel de políticas do Supabase. **[confirmado]** que os links existem; o conteúdo apontado **[pendente]** de inspeção.

> Os links do painel do Supabase exigem login e contêm o identificador do projeto; por isso não foram copiados para a Wiki. Consulte o relatório original.

## Evidências e resultados
Banco iniciado no Supabase, com configurações de segurança, ajustes no projeto e integração entre os membros. **[confirmado]**

## Dificuldades e soluções
Não registradas no relatório.

## Relação com laboratórios anteriores
Primeiro laboratório do projeto.

## Decisões e justificativas
- Uso do Supabase como plataforma do PostgreSQL. **[confirmado]** (a justificativa não foi registrada).
- Posteriormente o banco passou por Neon e voltou ao Supabase; ver [Migração Neon → Supabase](../decisoes/migracao-neon-supabase.md).

## Pendências e dúvidas
- Quais tabelas existiam ao final deste encontro? **[pendente]** O relatório só lista a criação das tabelas no [laboratório de 26/08](2026-08-26-modelagem-funcoes-politicas.md).
- As políticas eram RLS? Os 12 scripts em `raw/politicas/` são políticas RLS (`CREATE POLICY ... TO authenticated`) e provavelmente correspondem ao link do relatório **[inferido]**; a data de criação **[pendente]**. Ver [Políticas RLS](../politicas/visao-geral.md).

## Fontes
- [Relatório de laboratório — Lab 01, p. 2](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf)
