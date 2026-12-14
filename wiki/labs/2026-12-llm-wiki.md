---
title: "Laboratório 7 — LLM Wiki (OKF)"
type: laboratorio
status: rascunho
created: 2026-12-11
updated: 2026-12-11
date: 2026-12
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf, raw/diagramas/, raw/dominio/minimundo.md, raw/documentacao/documentacao-do-projeto.md]
tags: [laboratorio, llm-wiki, okf, documentacao]
---

# Laboratório 7 — LLM Wiki (OKF)

**Data:** 12/2026

**Neste laboratório:**
- [Organização da Wiki](../sinteses/organizacao-da-wiki.md)
- [Inventário de fontes](../fontes/visao-geral.md)
- [Registro de alterações](../log.md)

## Tema e objetivos
**Implementação de uma LLM Wiki no padrão Open Knowledge Format (OKF).** O relatório registra só o tema: o dia da data está em branco (`/12/2026`) e o resumo está vazio. **[confirmado]**

Descrição do professor (relatada pela equipe): montar uma base de conhecimento a ser usada por um agente de IA, de forma que seja **atualizável**. **[relatado]**

## Fundamentação teórica
- Ideia de Karpathy: o agente **mantém** uma wiki em Markdown entre as fontes e as perguntas. **[relatado]**
- OKF: pasta de arquivos Markdown com frontmatter YAML; `type` é o único campo obrigatório. **[relatado]**
- Estrutura em três camadas neste repositório: `raw/` (evidências), `wiki/` (conhecimento compilado) e `CLAUDE.md` (regras do agente). Ver [Organização da Wiki](../sinteses/organizacao-da-wiki.md).

## Atividades realizadas
Ingestão inicial dos materiais da disciplina nesta Wiki (relatório dos laboratórios 01–06, diagramas, Minimundo e requisitos). Ver o [registro de alterações](../log.md). Responsáveis **[pendente]**.

## Implementação (SQL/código/comandos)
Não se aplica; a Wiki é só documentação, sem integração com LLM, embeddings ou banco vetorial.

## Evidências e resultados
Esta própria Wiki, com índice, log, páginas de laboratório, conceitos, decisões e pendências.

## Dificuldades e soluções
Não registradas.

## Relação com laboratórios anteriores
Consolida o conhecimento dos [Labs 01 a 06](../index.md) em um formato consultável por agente.

## Decisões e justificativas
Nenhuma registrada.

## Pendências e dúvidas
- Dia exato do laboratório, responsáveis, resumo e link do repositório **[pendente]**.
- Slides do laboratório ainda não ingeridos (`raw/`).

## Fontes
- [Relatório de laboratório — Lab 07, p. 10](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf)
