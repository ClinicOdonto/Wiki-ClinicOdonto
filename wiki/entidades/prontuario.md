---
title: "Prontuário"
type: entidade
status: em-revisao
created: 2026-12-11
updated: 2026-12-14
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/, raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [entidade, prontuario]
---

# Prontuário

Histórico odontológico do paciente, formado por registros de diagnóstico e tratamento. [confirmado]

## Atributos
| Atributo | Observação |
|---|---|
| Data do registro |  |
| Diagnóstico |  |
| Tratamento realizado |  |
| Observações clínicas |  |

## Relacionamentos
- N registros : 1 [paciente](paciente.md)

## Onde aparece
| Fonte | Como aparece |
|---|---|
| Minimundo | sim (vários registros por paciente) |
| MER e relacional | Prontuario |
| Diagrama de classes | Prontuario |
| MongoDB (Lab 02) | collection `Prontuario`, referenciada por `paciente_id` |
| Esquema físico (políticas SQL e labs) | tabela `prontuario` (`id_paciente`) |

## Regras de negócio e casos de uso
- Regras: [RN06](../regras-de-negocio/rn06-so-o-dentista-escreve-no-prontuario.md), [RN07](../regras-de-negocio/rn07-dentista-acessa-so-o-que-e-seu.md)
- Casos de uso: [Registrar prontuário](../casos-de-uso/registrar-prontuario.md), [Alterar prontuário](../casos-de-uso/alterar-prontuario.md), [Registrar evolução do tratamento](../casos-de-uso/registrar-evolucao-do-tratamento.md), [Consultar histórico odontológico](../casos-de-uso/consultar-historico-odontologico.md)

## Política de acesso
[`prontuario`](../politicas/prontuario.md)

## Pendências
C04 e C05 (múltiplos registros por paciente e atributo tratamento confirmados no Minimundo e em [Diagramas MER](diagramas-mer.md))

## Fontes
- [Minimundo](../../raw/dominio/minimundo.md) · [Diagramas MER](diagramas-mer.md) · [Diagramas UML](../fontes/diagramas-uml.md) · [Relatório dos laboratórios](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf) · [Políticas SQL](../../raw/politicas/)

## Implementação no código do ZIP atual

- `Prontuario` é entidade JPA na tabela `prontuario`, com UUID, `idPaciente`, diagnóstico, tratamento, data de registro e observação.
- O controlador expõe criação, listagem e busca por ID.
- Não há endpoint de atualização ou exclusão no controlador atual.
- `idPaciente` é UUID simples, sem associação JPA explícita. A entidade permite armazenar mais de um registro com o mesmo `idPaciente` em princípio; não foi identificada restrição de unicidade no código da entidade.
