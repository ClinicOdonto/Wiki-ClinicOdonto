---
title: "Políticas — tabela equipamento"
type: politica
status: rascunho
created: 2026-12-11
updated: 2026-12-11
source: [raw/politicas/equipamento.sql]
tags: [rls, politicas, equipamento]
---

# Políticas — tabela `equipamento`

A recepcionista administra os equipamentos. O dentista só consulta.

Entidade: **Equipamento** (ver [Modelo de domínio](../entidades/modelo-de-dominio.md)). Atores: [Recepcionista](../atores/recepcionista.md) e [Dentista](../atores/dentista.md). **4** política(s). **[confirmado]**

## Políticas, uma a uma
| Política | Operação | Quem | O que permite | Condição técnica |
|---|---|---|---|---|
| `recepcionista e dentista visualizam equipamentos` | SELECT | Recepcionista e Dentista | Os dois perfis veem todos os equipamentos. | `is_recepcionista()` ou `is_dentista()` |
| `recepcionista cadastra equipamentos` | INSERT | Recepcionista | Só a recepcionista cadastra. | `is_recepcionista()` |
| `recepcionista atualiza equipamentos` | UPDATE | Recepcionista | Só a recepcionista altera. | `is_recepcionista()` (leitura e gravação) |
| `recepcionista exclui equipamentos` | DELETE | Recepcionista | Só a recepcionista exclui. | `is_recepcionista()` |

## O que não é permitido
- O dentista não cadastra, altera nem exclui equipamentos.

## Fonte
- [`equipamento.sql`](../../raw/politicas/equipamento.sql) · visão geral em [Políticas de acesso (RLS)](visao-geral.md)
