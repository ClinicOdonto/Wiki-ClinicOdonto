---
title: "Laboratório 2 — Modelagem de dados (PostgreSQL e MongoDB)"
type: laboratorio
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
date: 2026-08-26
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [laboratorio, modelagem, postgresql, mongodb, politicas]
---

# Laboratório 2 — Modelagem de dados (PostgreSQL e MongoDB)

**Data:** 26/08/2026

**Neste laboratório:**
- [Diagramas MER](../entidades/diagramas-mer.md)
- [Modelagem orientada a documentos (MongoDB)](../sinteses/modelagem-documentos-mongodb.md)
- [Decisão: embutir × referenciar](../decisoes/modelagem-mongodb-embutir-vs-referenciar.md)
- [Modelo de domínio](../entidades/modelo-de-dominio.md)

## Tema e objetivos
- **Tema:** modelagem e implementação do banco de dados com Supabase e MongoDB. **[confirmado]**
- Avançar da configuração inicial para a implementação: tabelas, funções, políticas e esquema visual (relacional) e adaptação do modelo para documentos (MongoDB). **[confirmado]**

## Fundamentação teórica
- [Modelagem orientada a documentos (MongoDB)](../sinteses/modelagem-documentos-mongodb.md)
- [Banco de dados e segurança](../sinteses/banco-de-dados-e-seguranca.md)

## Atividades realizadas
**Relacional (o relatório intitula o bloco "Neon"):**

| Atividade | Responsável |
|---|---|
| Criação das tabelas | Kamilly |
| Definição e implementação das funções | Júlia e Kamilly |
| Esquema visual do modelo relacional | Kamilly |
| Definição dos relacionamentos entre tabelas | Kamilly |
| Configuração das políticas de acesso **no Supabase** | Kamilly e Júlia |

**MongoDB (todas por Isabel):** criação do banco; adaptação do modelo conceitual para documentos; definição de coleções e documentos; análise das características do modelo; boas práticas; estruturação considerando um banco não relacional. **[confirmado]**

## Implementação (SQL/código/comandos)
Sem SQL ou código no relatório. As funções de apoio de segurança aparecem na Wiki como **[relatado]** em [Banco de dados e segurança](../sinteses/banco-de-dados-e-seguranca.md). O relatório cita um link do MongoDB Atlas (não copiado aqui).

## Evidências e resultados
**Relacional:** tabelas, funções, políticas, comandos e modelo relacional visual criados. **[confirmado]**

**MongoDB:** banco `ClinicOdonto` com **5 collections** — Paciente, Dentista, Recepcionista, Consultas e Prontuário. **[confirmado]**

| Dado | Tratamento | Motivo registrado |
|---|---|---|
| Pagamento | **embutido** em `Consultas` | relação 1:1, não existe sem a consulta, lido junto com ela |
| Tratamento | **embutido** em `Consultas` | idem |
| Paciente (`paciente_id`) | referência `ObjectId` em `Consultas` e em `Prontuario` | existe de forma independente; relação 1:N |
| Dentista (`dentista_id`) | referência `ObjectId` em `Consultas` | idem |
| Recepcionista (`recepcionista_id`) | referência `ObjectId` em `Consultas` | idem |

O prontuário foi referenciado por ser a ficha clínica geral do paciente, existir independentemente das consultas e, segundo o relatório, haver **um por paciente**. Ver [decisão de modelagem](../decisoes/modelagem-mongodb-embutir-vs-referenciar.md).

## Dificuldades e soluções
Não registradas.

## Relação com laboratórios anteriores
Continua o [Lab 01](2026-08-12-supabase-postgresql.md): sai da configuração para tabelas e modelo.

## Decisões e justificativas
[Modelagem MongoDB: embutir vs referenciar](../decisoes/modelagem-mongodb-embutir-vs-referenciar.md).

## Pendências e dúvidas
A identificação de Neon no título do bloco de atividades e de Supabase no resumo é uma divergência de redação do relatório, contextualizada pela migração posterior concluída no Lab 05. Não é uma pendência do projeto. As decisões de modelagem que ainda podem impactar evoluções estão listadas em [Pendências](../pendencias/visao-geral.md): C04 e C05. A ausência de algumas entidades na modelagem MongoDB é uma diferença entre modelos, não uma obrigação de adicionar todas as entidades às collections.

## Fontes
- [Relatório de laboratório — Lab 02, p. 3–4](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf)
