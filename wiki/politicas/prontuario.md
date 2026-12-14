---
title: "Políticas — tabela prontuario"
type: politica
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/politicas/prontuario.sql]
tags: [rls, politicas, prontuario]
---

# Políticas — tabela `prontuario`

O dentista escreve nos prontuários dos pacientes que atende. A recepcionista só lê.

Entidade: **Prontuário** (ver [Modelo de domínio](../entidades/modelo-de-dominio.md)). Atores: [Recepcionista](../atores/recepcionista.md) e [Dentista](../atores/dentista.md). **3** política(s). **[confirmado]**

## Políticas, uma a uma
| Política | Operação | Quem | O que permite | Condição técnica |
|---|---|---|---|---|
| `recepcionista e dentista visualizam prontuarios` | SELECT | Recepcionista e Dentista | A recepcionista vê todos os prontuários. O dentista vê os dos pacientes que atende. | `is_recepcionista()` ou existe consulta com `id_paciente = prontuario.id_paciente` e `id_dentista = auth_dentista_id()` |
| `dentista cadastra prontuarios` | INSERT | Dentista | O dentista cria registros para pacientes que atende. | `is_dentista()` e tem consulta com o paciente |
| `dentista atualiza prontuarios` | UPDATE | Dentista | O dentista altera registros de pacientes que atende. | `is_dentista()` e tem consulta com o paciente (leitura e gravação) |

## O que não é permitido
- A recepcionista não cria nem altera prontuários.
- Ninguém exclui prontuários pelas políticas atuais.

## Observações
- Condiz com o caso de uso em que só o dentista registra e altera prontuário.

## Fonte
- [`prontuario.sql`](../../raw/politicas/prontuario.sql) · visão geral em [Políticas de acesso (RLS)](visao-geral.md)
