---
title: "Pendências e melhorias futuras"
type: sintese
status: estavel
created: 2026-12-11
updated: 2026-12-13
source: [projeto ClinicaOdontologica.zip, raw/diagramas/, raw/dominio/minimundo.md, raw/politicas/, raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [pendencias, melhorias, roadmap]
---

# Pendências e melhorias futuras

Esta página reúne somente itens que podem orientar uma correção, uma decisão necessária para evoluir funcionalidades ou uma melhoria técnica com benefício identificável. Divergências históricas entre relatórios, decisões já concluídas e ajustes exclusivamente editoriais foram retirados da lista ativa e preservados em [Histórico de questões documentais](../historico/questoes-documentais/).

## Melhorias funcionais e regras de negócio

| ID | Tema | Natureza | Observação |
|---|---|---|---|
| [P01](p01-quem-confirma-a-consulta.md) | Confirmação da consulta | Definição funcional | Definir ator e transições de status antes de ampliar o fluxo de agendamento. |
| [P02](p02-estoque-de-equipamentos.md) | Controle de estoque | Opcional | Só implementar se o controle de quantidade fizer parte do escopo da clínica. |
| [P03](p03-status-de-falta-e-comparecimento.md) | Falta e comparecimento | Definição funcional | Definir como esses eventos serão persistidos e refletidos no status da consulta. |

## Segurança e autorização

| ID | Tema | Natureza | Observação |
|---|---|---|---|
| [P04](p04-rls-ativo-e-conexao-do-backend.md) | RLS, JWT e autorização por perfil | Melhoria importante | Validar a segurança ponta a ponta e definir quem pode cadastrar recepcionistas. A antiga P05 foi incorporada aqui. |

## Melhorias técnicas

| ID | Tema | Natureza | Observação |
|---|---|---|---|
| [P07](p07-estrategia-de-schema-e-flyway.md) | Versionamento do schema | Manutenção | Definir uma estratégia reproduzível para evolução do banco; não é apresentada como falha confirmada do banco atual. |
| [P08](p08-cache-redis-na-configuracao-atual.md) | Tecnologia de cache | Decisão técnica | Manter Caffeine ou ativar Redis somente se houver requisito para isso. Não é necessário ativar Redis por obrigação histórica. |
| [P09](p09-getversion-da-recepcionista.md) | Getter de versão da Recepcionista | Correção técnica | Método sem retorno usado pelo serviço; requer revisão e validação de compilação. |

## Limites da revisão

A análise do código foi estática. Não foram executados build ou testes, nem acessados banco, Supabase Storage, Redis, variáveis de ambiente ou Postman. A P09 foi identificada pela leitura do código; sua confirmação operacional depende de compilação e testes.

## Fontes

[Relatório dos laboratórios](../fontes/relatorio-dos-laboratorios.md) · [Diagramas UML](../fontes/diagramas-uml.md) · [Diagramas MER](../entidades/diagramas-mer.md) · [Políticas SQL](../fontes/politicas-sql.md) · [Arquitetura backend](../sinteses/arquitetura-backend.md) · ZIP da aplicação.
