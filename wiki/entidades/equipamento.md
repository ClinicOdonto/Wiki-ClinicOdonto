---
title: "Equipamento"
type: entidade
status: em-revisao
created: 2026-12-11
updated: 2026-12-14
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/, raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [entidade, equipamento]
---

# Equipamento

Equipamento usado nos atendimentos, classificado em uma categoria. [confirmado]

## Atributos
| Atributo | Observação |
|---|---|
| Identificação | própria de cada equipamento |
| Nome |  |
| Marca |  |
| Custo |  |
| Data de validade | `validade` no MER |

## Relacionamentos
- N equipamentos : 1 [categoria](categoria-equipamento.md) (Minimundo; o relacional leu o contrário, C12)
- N:N com [consulta](consulta.md), via [uso de equipamento](uso-equipamento.md)

## Onde aparece
| Fonte | Como aparece |
|---|---|
| Minimundo | sim |
| MER e relacional | Equipamento |
| Diagrama de classes | não aparece |
| MongoDB (Lab 02) | não aparece |
| Esquema físico (políticas SQL e labs) | tabela `equipamento`; serviço com cache no Lab 04 |

## Regras de negócio e casos de uso
- Regras: [RN09](../regras-de-negocio/rn09-uso-de-equipamento-registrado-pelo-dentista.md)
- Casos de uso: nenhum

## Política de acesso
[`equipamento`](../politicas/equipamento.md)

## Pendências
[C06](../historico/questoes-documentais/c06-entidades-ausentes-em-algum-modelo.md), C12 (comparação de chaves em [Diagramas MER](diagramas-mer.md)), [P02](../pendencias/p02-estoque-de-equipamentos.md)

## Fontes
- [Minimundo](../../raw/dominio/minimundo.md) · [Diagramas MER](diagramas-mer.md) · [Diagramas UML](../fontes/diagramas-uml.md) · [Relatório dos laboratórios](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf) · [Políticas SQL](../../raw/politicas/)

## Implementação no código do ZIP atual

- `Equipamento` é entidade JPA na tabela `equipamento`, com UUID, nome, marca, validade, custo e `idCategoria` (UUID simples).
- O controlador expõe criação, listagem e busca por ID.
- A entidade não declara associação JPA com `CategoriaEquip`; o vínculo é armazenado em `idCategoria`.
- O código não apresenta operações de atualização/exclusão nem controle de quantidade/estoque no controlador/serviço atual.
