---
title: "Organização da Wiki"
type: sintese
status: estavel
created: 2026-12-11
updated: 2026-12-11
source: [CLAUDE.md]
tags: [wiki, okf, organizacao]
---

# Organização da Wiki

## Três camadas
| Camada | Pasta | Quem escreve |
|---|---|---|
| Evidências originais | `raw/` | a equipe; o agente só lê |
| Conhecimento compilado | `wiki/` | o agente, revisado pela equipe |
| Regras | `CLAUDE.md` e `GEMINI.md` | a equipe |

Também existem `modelos/` (modelos de página) e `tools/` (script de revisão).

## Pastas de `wiki/`
| Pasta | Conteúdo |
|---|---|
| `atores/` | recepcionista, dentista e administrador |
| `casos-de-uso/` | um caso de uso por página |
| `requisitos/` | RF01 a RF09 e requisitos não funcionais |
| `entidades/` | uma página por entidade, modelo de domínio e diagramas MER |
| `regras-de-negocio/` | RN01 a RN11 |
| `politicas/` | uma página por tabela, com cada política RLS |
| `labs/` | um resumo por laboratório |
| `sinteses/` | explicações transversais (cache, segurança, arquitetura, escalabilidade...) |
| `decisoes/` | decisões de projeto |
| `pendencias/` | contradições (C) e perguntas em aberto (P) |
| `fontes/` | uma página por fonte ingerida |
| `glossario/` | termos |
| `assets/` | imagens e logotipo (cópias para o site) |

`index.md` é o ponto de entrada e `log.md` registra cada operação.

## Convenções (OKF)
- Markdown com frontmatter YAML; `type` é obrigatório.
- Tipos: `indice`, `registro`, `laboratorio`, `sintese`, `decisao`, `entidade`, `ator`, `caso-de-uso`, `regra-de-negocio`, `requisito-funcional`, `requisito-nao-funcional`, `pendencia`, `fonte`, `politica`, `glossario`.
- Status: `rascunho`, `estavel`, `em-revisao`, `obsoleto` (e `resolvida` nas pendências).
- Links Markdown relativos e nomes de arquivo estáveis.

## Etiquetas de evidência
- `[confirmado]`: consta de fonte primária em `raw/`.
- `[relatado]`: vem de relato da equipe, sem fonte primária anexada.
- `[inferido]`: interpretação; deve ficar explícita.
- `[pendente]`: precisa de confirmação.

## Operações
Ingestão, consulta e revisão estão descritas em `CLAUDE.md`. O script `tools/revisar_wiki.py` verifica frontmatter, links, páginas órfãs e etiquetas.

## Fontes
- [Inventário de fontes](../fontes/visao-geral.md)
