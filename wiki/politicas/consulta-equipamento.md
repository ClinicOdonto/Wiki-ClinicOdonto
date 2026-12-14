---
title: "Políticas — tabela consulta_equipamento"
type: politica
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/politicas/consulta_equipamento.sql]
tags: [rls, politicas, consulta_equipamento]
---

# Políticas — tabela `consulta_equipamento`

Registra quais equipamentos foram usados em cada consulta. Só o dentista da consulta registra.

Entidade: **Uso de equipamento** (ver [Modelo de domínio](../entidades/modelo-de-dominio.md)). Atores: [Recepcionista](../atores/recepcionista.md) e [Dentista](../atores/dentista.md). **2** política(s). **[confirmado]**

## Políticas, uma a uma
| Política | Operação | Quem | O que permite | Condição técnica |
|---|---|---|---|---|
| `recepcionista e dentista visualizam utilizacao` | SELECT | Recepcionista e Dentista | A recepcionista vê todos os registros. O dentista vê os das próprias consultas. | `is_recepcionista()` ou existe consulta com `id = consulta_equipamento.id_consulta` e `id_dentista = auth_dentista_id()` |
| `dentista registra utilizacao de equipamento` | INSERT | Dentista | O dentista registra o uso de equipamento nas próprias consultas. | `is_dentista()` e a consulta é dele |

## O que não é permitido
- A recepcionista não registra nem altera o uso de equipamentos.
- Ninguém atualiza nem exclui registros de uso: não há política de UPDATE nem de DELETE. **[inferido]**

## Observações
- Corresponde à tabela `utiliza` (com `data_uso`) do [MER](../entidades/diagramas-mer.md).

## Fonte
- [`consulta_equipamento.sql`](../../raw/politicas/consulta_equipamento.sql) · visão geral em [Políticas de acesso (RLS)](visao-geral.md)
