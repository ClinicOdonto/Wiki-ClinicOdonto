---
title: "Decisão — Migração do Neon para o Supabase"
type: decisao
status: estavel
created: 2026-12-11
updated: 2026-12-13
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [neon, supabase, migracao]
---

# Decisão — Migração do Neon para o Supabase

- **Status:** executada conforme o relatório
- **Data:** 2026-10-21
- **Responsáveis:** Kamilly e Júlia

## Contexto da transição
O projeto iniciou sua estruturação no Supabase (Lab 01), utilizou Neon em etapas posteriores (Labs 02 e 04) e foi migrado para Supabase no Lab 05. A mudança foi concluída e faz parte do histórico do projeto; não representa uma pendência atual.

## Decisão
Migrar o banco do Neon para o Supabase.

## Justificativa
O relatório registra a migração no contexto da implementação do Supabase Storage com S3. Não informa uma justificativa técnica detalhada. Portanto, não se atribui uma motivação adicional à equipe.

## Consequências
A aplicação passou a utilizar o Supabase como provedor PostgreSQL e também utiliza o Supabase Storage. A configuração efetiva do ambiente deve ser consultada nas variáveis de ambiente e no painel, quando necessário.

## Evidências
- [Relatório — Lab 05, p. 7](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf) · [Histórico de questões documentais](../historico/questoes-documentais/c01-banco-usado-no-lab-02.md)
