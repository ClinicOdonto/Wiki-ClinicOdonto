---
title: "Políticas — tabela pagamento"
type: politica
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/politicas/pagamento.sql]
tags: [rls, politicas, pagamento]
---

# Políticas — tabela `pagamento`

A recepcionista administra todos os pagamentos. O dentista só consulta os das próprias consultas.

Entidade: **Pagamento** (ver [Modelo de domínio](../entidades/modelo-de-dominio.md)). Atores: [Recepcionista](../atores/recepcionista.md) e [Dentista](../atores/dentista.md). **4** política(s). **[confirmado]**

## Políticas, uma a uma
| Política | Operação | Quem | O que permite | Condição técnica |
|---|---|---|---|---|
| `recepcionista e dentista visualizam pagamentos` | SELECT | Recepcionista e Dentista | A recepcionista vê todos os pagamentos. O dentista vê os pagamentos das próprias consultas. | `is_recepcionista()` ou existe consulta com `id = pagamento.id_consulta` e `id_dentista = auth_dentista_id()` |
| `recepcionista cadastra pagamentos` | INSERT | Recepcionista | Só a recepcionista registra pagamentos. | `is_recepcionista()` |
| `recepcionista atualiza pagamentos` | UPDATE | Recepcionista | Só a recepcionista altera pagamentos. | `is_recepcionista()` (leitura e gravação) |
| `recepcionista exclui pagamentos` | DELETE | Recepcionista | Só a recepcionista exclui pagamentos. | `is_recepcionista()` |

## O que não é permitido
- O dentista não cadastra, altera nem exclui pagamentos.

## Observações
- O vínculo usa a coluna `pagamento.id_consulta`; o relacional desenhado usa `Consulta.idPagamento` (**C13**).
- O script chama a recepcionista de "(ADM)".

## Fonte
- [`pagamento.sql`](../../raw/politicas/pagamento.sql) · visão geral em [Políticas de acesso (RLS)](visao-geral.md)
