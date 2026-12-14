---
title: "Dentista"
type: entidade
status: em-revisao
created: 2026-12-11
updated: 2026-12-14
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/, raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [entidade, dentista]
---

# Dentista

Profissional responsável pelos atendimentos, vinculado a uma especialidade. [confirmado]

## Atributos
| Atributo | Observação |
|---|---|
| CPF |  |
| Nome |  |
| Telefone |  |
| E-mail |  |
| CRO | número de registro profissional |
| Especialidade | uma, no Minimundo e nas classes; o relacional tem outra leitura (C12) |

## Relacionamentos
- N dentistas : 1 [especialidade](especialidade.md) (Minimundo e classes)
- 1 dentista : N [consultas](consulta.md)

## Onde aparece
| Fonte | Como aparece |
|---|---|
| Minimundo | sim |
| MER e relacional | Dentista |
| Diagrama de classes | Dentista |
| MongoDB (Lab 02) | collection `dentista`, referenciada por `dentista_id` |
| Esquema físico (políticas SQL e labs) | tabela `dentistas` (coluna `usuario_id`) |

## Regras de negócio e casos de uso
- Regras: [RN03](../regras-de-negocio/rn03-consulta-com-paciente-dentista-e-recepcionista.md), [RN07](../regras-de-negocio/rn07-dentista-acessa-so-o-que-e-seu.md), [RN08](../regras-de-negocio/rn08-recepcionista-administra-cadastros-e-agenda.md)
- Casos de uso: [Consultar agenda de atendimento](../casos-de-uso/consultar-agenda-de-atendimento.md), [Registrar prontuário](../casos-de-uso/registrar-prontuario.md), [Alterar prontuário](../casos-de-uso/alterar-prontuario.md)

## Política de acesso
[`dentistas`](../politicas/dentistas.md)

## Pendências
C12 (comparação de chaves em [Diagramas MER](diagramas-mer.md)), [C15](../historico/questoes-documentais/c15-nomes-logicos-e-fisicos.md)

## Fontes
- [Minimundo](../../raw/dominio/minimundo.md) · [Diagramas MER](diagramas-mer.md) · [Diagramas UML](../fontes/diagramas-uml.md) · [Relatório dos laboratórios](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf) · [Políticas SQL](../../raw/politicas/)

## Implementação no código do ZIP atual

- `Dentista` é entidade JPA na tabela `dentistas`, com UUID, especialidade (`@ManyToOne` por `id_especialidade`), CRO, CPF, nome, e-mail e telefone.
- `DentistaController` expõe criação, listagem e busca por ID (`POST /dentistas`, `GET /dentistas`, `GET /dentistas/{id}`).
- Não há endpoints de atualização ou exclusão no controlador atual.
