---
title: "Categoria de equipamento"
type: entidade
status: em-revisao
created: 2026-12-11
updated: 2026-12-14
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/, raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [entidade, categoria-equipamento]
---

# Categoria de equipamento

Classificação dos equipamentos; exemplos citados no Minimundo: cirúrgicos, de esterilização, radiológicos ou instrumentais. [confirmado]

## Atributos
| Atributo | Observação |
|---|---|
| Descrição | MER; o Minimundo lista os quatro valores |

## Relacionamentos
- 1 categoria : N [equipamentos](equipamento.md)

## Onde aparece
| Fonte | Como aparece |
|---|---|
| Minimundo | sim |
| MER e relacional | Categoria_equip |
| Diagrama de classes | não aparece |
| MongoDB (Lab 02) | não aparece |
| Esquema físico (políticas SQL e labs) | tabela `categoria_equip`; serviço `CategoriaEquip` no Lab 04 |

## Regras de negócio e casos de uso
- Regras: nenhuma
- Casos de uso: nenhum

## Política de acesso
[`categoria_equip`](../politicas/categoria-equip.md)

## Pendências
[C06](../historico/questoes-documentais/c06-entidades-ausentes-em-algum-modelo.md), C12 (comparação de chaves em [Diagramas MER](diagramas-mer.md))

## Fontes
- [Minimundo](../../raw/dominio/minimundo.md) · [Diagramas MER](diagramas-mer.md) · [Diagramas UML](../fontes/diagramas-uml.md) · [Relatório dos laboratórios](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf) · [Políticas SQL](../../raw/politicas/)

## Implementação no código do ZIP atual

- `CategoriaEquip` é entidade JPA na tabela `categoria_equip`, com UUID e descrição.
- O controlador expõe criação, listagem e busca por ID.
- A relação com equipamento não é mapeada como associação JPA nesta classe; `Equipamento` armazena `idCategoria`.
