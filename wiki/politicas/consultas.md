---
title: "Políticas — tabela consultas"
type: politica
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/politicas/consulta.sql]
tags: [rls, politicas, consultas]
---

# Políticas — tabela `consultas`

A recepcionista administra todas as consultas. O dentista vê e atualiza só as suas, e não cria nem exclui.

Entidade: **Consulta** (ver [Modelo de domínio](../entidades/modelo-de-dominio.md)). Atores: [Recepcionista](../atores/recepcionista.md) e [Dentista](../atores/dentista.md). **4** política(s). **[confirmado]**

## Políticas, uma a uma
| Política | Operação | Quem | O que permite | Condição técnica |
|---|---|---|---|---|
| `recepcionista e dentista visualizam consultas` | SELECT | Recepcionista e Dentista | A recepcionista vê todas as consultas. O dentista vê as consultas em que é o responsável. | `is_recepcionista()` ou `id_dentista = auth_dentista_id()` |
| `recepcionista cadastra consultas` | INSERT | Recepcionista | Só a recepcionista agenda consultas. | `is_recepcionista()` |
| `recepcionista e dentista atualizam consultas` | UPDATE | Recepcionista e Dentista | A recepcionista altera qualquer consulta. O dentista altera as próprias. | `is_recepcionista()` ou `id_dentista = auth_dentista_id()` (leitura e gravação) |
| `recepcionista exclui consultas` | DELETE | Recepcionista | Só a recepcionista exclui consultas. | `is_recepcionista()` |

## O que não é permitido
- O dentista não cadastra nem exclui consultas.

## Observações
- O dentista pode alterar qualquer campo da própria consulta (data e horário inclusive), pois o RLS não restringe colunas; nos [casos de uso](../fontes/diagramas-uml.md), "Reagendar consulta" é da recepcionista. **[inferido]**
- A política não impede dois agendamentos no mesmo horário; essa regra está no backend (diagramas de sequência e de atividade).

## Fonte
- [`consulta.sql`](../../raw/politicas/consulta.sql) · visão geral em [Políticas de acesso (RLS)](visao-geral.md)
