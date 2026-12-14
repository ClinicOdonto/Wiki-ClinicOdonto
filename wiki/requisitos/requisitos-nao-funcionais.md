---
title: "Requisitos não funcionais"
type: requisito-nao-funcional
status: rascunho
created: 2026-12-11
updated: 2026-12-11
source: [raw/documentacao/documentacao-do-projeto.md, raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [requisito-nao-funcional, rnf]
---

# Requisitos não funcionais

O documento numera 9 linhas, mas a linha 7 reúne duas qualidades; são 10 qualidades. [confirmado]

| Qualidade | Definição na fonte | Evidência nas outras fontes |
|---|---|---|
| Segurança | proteção dos dados e controle de acesso | [Políticas RLS](../politicas/visao-geral.md) (Labs 01 e 02) |
| Privacidade | proteção das informações dos pacientes | regra da Wiki de não registrar dados reais; bucket privado [relatado] |
| Desempenho | tempo de resposta adequado | cache ([Cache-Aside](../sinteses/cache-aside.md), Labs 04 e 06) |
| Disponibilidade | disponível durante o funcionamento da clínica | leituras AP com cache ([Lab 06](../labs/2026-11-04-cap-acid-base.md)) |
| Confiabilidade | funcionamento consistente, menos falhas | testes automatizados (Lab 04) |
| Integridade dos dados | informações corretas e consistentes | [bloqueio otimista](../sinteses/concorrencia-otimista.md) (Lab 06) |
| Usabilidade | facilidade de uso | sem evidência (sem frontend) |
| Manutenibilidade | corrigir, modificar e evoluir | arquitetura em camadas ([backend](../sinteses/arquitetura-backend.md)) |
| Escalabilidade | suportar crescimento | [Lab 03](../labs/2026-09-09-escalabilidade.md) (conceitual) |
| Compatibilidade | ambientes e dispositivos definidos | sem evidência |

A coluna de evidência é um cruzamento feito na ingestão. [inferido]

## Fontes
- [Documentação do projeto](../../raw/documentacao/documentacao-do-projeto.md)
