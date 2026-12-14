---
title: "Políticas — tabela categoria_equip"
type: politica
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/politicas/categoria_equip.sql]
tags: [rls, politicas, categoria_equip]
---

# Políticas — tabela `categoria_equip`

A recepcionista administra as categorias de equipamento. O dentista só consulta.

Entidade: **Categoria de equipamento** (ver [Modelo de domínio](../entidades/modelo-de-dominio.md)). Atores: [Recepcionista](../atores/recepcionista.md) e [Dentista](../atores/dentista.md). **4** política(s). **[confirmado]**

## Políticas, uma a uma
| Política | Operação | Quem | O que permite | Condição técnica |
|---|---|---|---|---|
| `recepcionista e dentista visualizam categorias` | SELECT | Recepcionista e Dentista | Os dois perfis veem todas as categorias. | `is_recepcionista()` ou `is_dentista()` |
| `recepcionista cadastra categorias` | INSERT | Recepcionista | Só a recepcionista cadastra. | `is_recepcionista()` |
| `recepcionista atualiza categorias` | UPDATE | Recepcionista | Só a recepcionista altera. | `is_recepcionista()` (leitura e gravação) |
| `recepcionista exclui categorias` | DELETE | Recepcionista | Só a recepcionista exclui. | `is_recepcionista()` |

## O que não é permitido
- O dentista não cadastra, altera nem exclui categorias.

## Observações
- O comentário do script chama a recepcionista de "(ADM)" e fala em categorias, instrumentais e kits; "kits" não aparece em outras fontes.
- O comentário diz que o dentista "registra os instrumentais utilizados nas próprias consultas"; isso é feito na tabela [`consulta_equipamento`](consulta-equipamento.md).

## Fonte
- [`categoria_equip.sql`](../../raw/politicas/categoria_equip.sql) · visão geral em [Políticas de acesso (RLS)](visao-geral.md)
