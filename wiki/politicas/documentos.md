---
title: "Políticas — tabela documentos"
type: politica
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/politicas/documentos.sql]
tags: [rls, politicas, documentos]
---

# Políticas — tabela `documentos`

Documentos anexados a pacientes: a recepcionista só lê, e o dentista lê, cria e altera os dos pacientes que atende.

Entidade: **Documento** (ver [Modelo de domínio](../entidades/modelo-de-dominio.md)). Atores: [Recepcionista](../atores/recepcionista.md) e [Dentista](../atores/dentista.md). **3** política(s). **[confirmado]**

## Políticas, uma a uma
| Política | Operação | Quem | O que permite | Condição técnica |
|---|---|---|---|---|
| `recepcionista e dentista visualizam documentos` | SELECT | Recepcionista e Dentista | A recepcionista vê todos os documentos. O dentista vê os de pacientes que atende. | `is_recepcionista()` ou (`is_dentista()` e tem consulta com `documentos.id_paciente`) |
| `dentista cadastra documentos` | INSERT | Dentista | O dentista anexa documentos de pacientes que atende. | `is_dentista()` e tem consulta com o paciente |
| `dentista atualiza documentos` | UPDATE | Dentista | O dentista altera documentos de pacientes que atende. | `is_dentista()` e tem consulta com o paciente (leitura e gravação) |

## O que não é permitido
- A recepcionista não cria nem altera documentos.
- Ninguém exclui documentos pelas políticas RLS.

## Observações
- A tabela `documentos` corresponde ao armazenamento do [Lab 05](../labs/2026-10-21-object-storage.md). O RLS cobre só os metadados no banco; o acesso ao arquivo no bucket é outro controle. **[inferido]**
- O script chama a recepcionista de "(ADM)".

## Fonte
- [`documentos.sql`](../../raw/politicas/documentos.sql) · visão geral em [Políticas de acesso (RLS)](visao-geral.md)
