---
title: "Políticas — tabela recepcionistas"
type: politica
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/politicas/recepcionista.sql]
tags: [rls, politicas, recepcionistas]
---

# Políticas — tabela `recepcionistas`

Cada recepcionista só vê e altera o próprio cadastro.

Entidade: **Recepcionista** (ver [Modelo de domínio](../entidades/modelo-de-dominio.md)). Atores: [Recepcionista](../atores/recepcionista.md) e [Dentista](../atores/dentista.md). **2** política(s). **[confirmado]**

## Políticas, uma a uma
| Política | Operação | Quem | O que permite | Condição técnica |
|---|---|---|---|---|
| `recepcionista visualiza proprio cadastro` | SELECT | Recepcionista | A recepcionista vê apenas o próprio registro. | `usuario_id = auth.uid()` |
| `recepcionista atualiza proprio cadastro` | UPDATE | Recepcionista | A recepcionista altera apenas o próprio registro. | `usuario_id = auth.uid()` (leitura e gravação) |

## O que não é permitido
- Não há política de INSERT nem de DELETE: pela regra do RLS, o que não tem política é negado. **[inferido]**
- O dentista não tem política nesta tabela.

## Observações
- Quem cadastra recepcionistas não está definido nos scripts. **[pendente]**
- O `GET /recepcionistas` do [Lab 06](../labs/2026-11-04-cap-acid-base.md) lista recepcionistas; com este RLS, uma recepcionista autenticada veria só o próprio registro. Se a listagem completa funciona, o backend provavelmente não passa por essas políticas. **[pendente]**

## Fonte
- [`recepcionista.sql`](../../raw/politicas/recepcionista.sql) · visão geral em [Políticas de acesso (RLS)](visao-geral.md)
