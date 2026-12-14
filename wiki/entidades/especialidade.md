---
title: "Especialidade"
type: entidade
status: em-revisao
created: 2026-12-11
updated: 2026-12-14
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/, raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [entidade, especialidade]
---

# Especialidade

Área da odontologia à qual o dentista está vinculado. Exemplos: Ortodontia, Endodontia, Implantodontia e Periodontia. [confirmado]

## Atributos
| Atributo | Observação |
|---|---|
| Nome |  |
| Descrição | MER e diagrama de classes; o Minimundo só dá exemplos |

## Relacionamentos
- relação com [dentista](dentista.md): 1 especialidade : N dentistas no Minimundo; o MER e o relacional leem o contrário (C12)

## Onde aparece
| Fonte | Como aparece |
|---|---|
| Minimundo | sim (exemplos) |
| MER e relacional | Especialidade |
| Diagrama de classes | Especialidade |
| MongoDB (Lab 02) | não é collection |
| Esquema físico (políticas SQL e labs) | tabela `especialidade` |

## Regras de negócio e casos de uso
- Regras: nenhuma
- Casos de uso: nenhum

## Política de acesso
[`especialidade`](../politicas/especialidade.md)

## Pendências
C12 (comparação de chaves em [Diagramas MER](diagramas-mer.md))

## Fontes
- [Minimundo](../../raw/dominio/minimundo.md) · [Diagramas MER](diagramas-mer.md) · [Diagramas UML](../fontes/diagramas-uml.md) · [Relatório dos laboratórios](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf) · [Políticas SQL](../../raw/politicas/)

## Implementação no código do ZIP atual

- `Especialidade` é entidade JPA na tabela `especialidade`, com UUID e nome.
- O controlador expõe criação, listagem e busca por ID.
- `Dentista` possui associação `@ManyToOne` com `Especialidade`, pela coluna `id_especialidade`.
