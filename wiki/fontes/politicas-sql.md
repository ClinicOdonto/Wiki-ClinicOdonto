---
title: "Fonte — Políticas SQL (RLS)"
type: fonte
status: rascunho
created: 2026-12-11
updated: 2026-12-11
source: [raw/politicas/]
tags: [fonte, politicas]
---

# Fonte — Políticas SQL (RLS)

- **Tipo:** 12 scripts SQL
- **Arquivo(s) em `raw/`:** `raw/politicas/*.sql`

## O que contém
Uma política por operação e tabela, para os perfis recepcionista e dentista. O arquivo `assistente_dentista.sql` contém só "não tem".

## Páginas que usam
[Políticas de acesso](../politicas/visao-geral.md), [atores](../atores/visao-geral.md), [regras de negócio](../regras-de-negocio/rn07-dentista-acessa-so-o-que-e-seu.md).

## Limitações
Sem a definição das funções e sem `ENABLE ROW LEVEL SECURITY` ([P04](../pendencias/p04-rls-ativo-e-conexao-do-backend.md)). Os arquivos usam quebra de linha do Windows e não foram alterados.
