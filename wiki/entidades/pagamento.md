---
title: "Pagamento"
type: entidade
status: em-revisao
created: 2026-12-11
updated: 2026-12-14
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/, raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [entidade, pagamento]
---

# Pagamento

Valor devido ou pago por uma consulta, com forma e status próprios. [confirmado]

## Atributos
| Atributo | Observação |
|---|---|
| Valor | `BigDecimal` nas classes |
| Data do pagamento | `data_pag` no MER |
| Forma de pagamento | exemplos no Minimundo: PIX, cartão de crédito, cartão de débito ou dinheiro |
| Status | exemplos no Minimundo: pago, pendente ou cancelado |

## Relacionamentos
- 1:1 com [consulta](consulta.md)
- N pagamentos : 1 [recepcionista](recepcionista.md) que registra

## Onde aparece
| Fonte | Como aparece |
|---|---|
| Minimundo | sim |
| MER e relacional | Pagamento |
| Diagrama de classes | Pagamento |
| MongoDB (Lab 02) | embutido em `Consultas` |
| Esquema físico (políticas SQL e labs) | tabela `pagamento` (`id_consulta`) |

## Regras de negócio e casos de uso
- Regras: [RN04](../regras-de-negocio/rn04-cada-consulta-gera-um-pagamento.md), [RN05](../regras-de-negocio/rn05-pagamento-registrado-pela-recepcionista.md)
- Casos de uso: nenhum

## Política de acesso
[`pagamento`](../politicas/pagamento.md)

## Pendências
[C07](../historico/questoes-documentais/c07-vinculo-do-pagamento.md), C13 (comparação da chave 1:1 em [Diagramas MER](diagramas-mer.md))

## Fontes
- [Minimundo](../../raw/dominio/minimundo.md) · [Diagramas MER](diagramas-mer.md) · [Diagramas UML](../fontes/diagramas-uml.md) · [Relatório dos laboratórios](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf) · [Políticas SQL](../../raw/politicas/)

## Implementação no código do ZIP atual

- `Pagamento` é entidade JPA na tabela `pagamento`, com UUID, `idConsulta`, `idRecepcionista`, valor (`BigDecimal`), data, forma de pagamento e status.
- O controlador expõe criação, listagem e busca por ID.
- Os vínculos com consulta e recepcionista são UUID simples; não há associações JPA explícitas.
- A regra de negócio de um pagamento por consulta não está demonstrada por validação no controlador/serviço atual.
