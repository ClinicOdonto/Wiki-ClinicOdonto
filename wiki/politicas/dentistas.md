---
title: "Políticas — tabela dentistas"
type: politica
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/politicas/dentista.sql]
tags: [rls, politicas, dentistas]
---

# Políticas — tabela `dentistas`

A recepcionista administra os dentistas. Cada dentista vê e altera apenas o próprio cadastro.

Entidade: **Dentista** (ver [Modelo de domínio](../entidades/modelo-de-dominio.md)). Atores: [Recepcionista](../atores/recepcionista.md) e [Dentista](../atores/dentista.md). **4** política(s). **[confirmado]**

## Políticas, uma a uma
| Política | Operação | Quem | O que permite | Condição técnica |
|---|---|---|---|---|
| `recepcionista e dentista visualizam dentistas` | SELECT | Recepcionista e Dentista | A recepcionista vê todos os dentistas. O dentista vê só o próprio cadastro. | `is_recepcionista()` ou `usuario_id = auth.uid()` |
| `recepcionista cadastra dentistas` | INSERT | Recepcionista | Só a recepcionista cadastra dentistas. | `is_recepcionista()` |
| `recepcionista e dentista atualizam dentistas` | UPDATE | Recepcionista e Dentista | A recepcionista altera qualquer dentista. O dentista altera o próprio cadastro. | `is_recepcionista()` ou `usuario_id = auth.uid()` (leitura e gravação) |
| `recepcionista exclui dentistas` | DELETE | Recepcionista | Só a recepcionista exclui dentistas. | `is_recepcionista()` |

## O que não é permitido
- O dentista não vê os cadastros dos colegas, não cadastra nem exclui dentistas.

## Observações
- O RLS controla linhas, não colunas: o dentista pode alterar qualquer campo do próprio cadastro (CRO e CPF inclusive). **[inferido]**
- Um relato anterior cita a função `proteger_usuario_id()`, que pode proteger o campo `usuario_id`; ela não está nos scripts. **[relatado]**

## Fonte
- [`dentista.sql`](../../raw/politicas/dentista.sql) · visão geral em [Políticas de acesso (RLS)](visao-geral.md)
