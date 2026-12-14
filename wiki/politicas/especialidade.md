---
title: "Políticas — tabela especialidade"
type: politica
status: rascunho
created: 2026-12-11
updated: 2026-12-11
source: [raw/politicas/especialidade.sql]
tags: [rls, politicas, especialidade]
---

# Políticas — tabela `especialidade`

A recepcionista administra as especialidades. O dentista só consulta.

Entidade: **Especialidade** (ver [Modelo de domínio](../entidades/modelo-de-dominio.md)). Atores: [Recepcionista](../atores/recepcionista.md) e [Dentista](../atores/dentista.md). **4** política(s). **[confirmado]**

## Políticas, uma a uma
| Política | Operação | Quem | O que permite | Condição técnica |
|---|---|---|---|---|
| `recepcionista e dentista visualizam especialidades` | SELECT | Recepcionista e Dentista | Os dois perfis veem todas as especialidades. | `is_recepcionista()` ou `is_dentista()` |
| `recepcionista cadastra especialidades` | INSERT | Recepcionista | Só a recepcionista cadastra. | `is_recepcionista()` |
| `recepcionista atualiza especialidades` | UPDATE | Recepcionista | Só a recepcionista altera. | `is_recepcionista()` (leitura e gravação) |
| `recepcionista exclui especialidades` | DELETE | Recepcionista | Só a recepcionista exclui. | `is_recepcionista()` |

## O que não é permitido
- O dentista não cadastra, altera nem exclui especialidades.

## Fonte
- [`especialidade.sql`](../../raw/politicas/especialidade.sql) · visão geral em [Políticas de acesso (RLS)](visao-geral.md)
