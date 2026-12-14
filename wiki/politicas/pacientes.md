---
title: "Políticas — tabela pacientes"
type: politica
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/politicas/paciente.sql]
tags: [rls, politicas, pacientes]
---

# Políticas — tabela `pacientes`

A recepcionista administra todos os pacientes. O dentista só enxerga os pacientes que atende.

Entidade: **Paciente** (ver [Modelo de domínio](../entidades/modelo-de-dominio.md)). Atores: [Recepcionista](../atores/recepcionista.md) e [Dentista](../atores/dentista.md). **4** política(s). **[confirmado]**

## Políticas, uma a uma
| Política | Operação | Quem | O que permite | Condição técnica |
|---|---|---|---|---|
| `recepcionista e dentista visualizam pacientes` | SELECT | Recepcionista e Dentista | A recepcionista vê todos os pacientes. O dentista vê apenas pacientes com os quais tem ao menos uma consulta. | `is_recepcionista()` ou existe consulta com `id_paciente = pacientes.id` e `id_dentista = auth_dentista_id()` |
| `recepcionista cadastra pacientes` | INSERT | Recepcionista | Só a recepcionista cadastra pacientes. | `is_recepcionista()` |
| `recepcionista atualiza pacientes` | UPDATE | Recepcionista | Só a recepcionista altera dados de pacientes. | `is_recepcionista()` (leitura e gravação) |
| `recepcionista exclui pacientes` | DELETE | Recepcionista | Só a recepcionista exclui pacientes. | `is_recepcionista()` |

## O que não é permitido
- O dentista não cadastra, altera nem exclui pacientes.

## Observações
- "Pacientes que atende" significa ter qualquer consulta com o dentista: a política **não filtra pelo status** da consulta (inclusive canceladas). **[confirmado]** no SQL.

## Fonte
- [`paciente.sql`](../../raw/politicas/paciente.sql) · visão geral em [Políticas de acesso (RLS)](visao-geral.md)
