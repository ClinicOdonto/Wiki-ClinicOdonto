---
title: "Uso de equipamento"
type: entidade
status: em-revisao
created: 2026-12-11
updated: 2026-12-13
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/, raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [entidade, uso-equipamento]
---

# Uso de equipamento

Associação entre consulta e equipamento, com a data de uso. [confirmado]

## Atributos
| Atributo | Observação |
|---|---|
| Data de uso | registrada em cada consulta realizada |
| Chaves | consulta e equipamento (PK composta no relacional) |

## Relacionamentos
- N:N entre [consulta](consulta.md) e [equipamento](equipamento.md)

## Onde aparece
| Fonte | Como aparece |
|---|---|
| Minimundo | sim |
| MER e relacional | utiliza (com `data_uso`) |
| Diagrama de classes | não aparece |
| MongoDB (Lab 02) | não aparece |
| Esquema físico (políticas SQL e labs) | tabela `consulta_equipamento` (`id_consulta`) |

## Regras de negócio e casos de uso
- Regras: [RN09](../regras-de-negocio/rn09-uso-de-equipamento-registrado-pelo-dentista.md)
- Casos de uso: nenhum

## Política de acesso
[`consulta_equipamento`](../politicas/consulta-equipamento.md)

## Pendências
[C06](../historico/questoes-documentais/c06-entidades-ausentes-em-algum-modelo.md), [C15](../historico/questoes-documentais/c15-nomes-logicos-e-fisicos.md)

## Fontes
- [Minimundo](../../raw/dominio/minimundo.md) · [Diagramas MER](diagramas-mer.md) · [Diagramas UML](../fontes/diagramas-uml.md) · [Relatório dos laboratórios](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf) · [Políticas SQL](../../raw/politicas/)

## Implementação no código do ZIP atual

- A associação é implementada por `ConsultaEquipamento`, entidade JPA na tabela `consulta_equipamento`, com chave composta `ConsultaEquipamentoId` e campo `dataUso`.
- Há repositório, serviço e controlador próprios. O controlador expõe criação, listagem e busca pela combinação `idConsulta` e `idEquipamento`.
- A entidade de associação mantém a chave composta, mas não declara associações JPA `@ManyToOne` para consulta e equipamento.
