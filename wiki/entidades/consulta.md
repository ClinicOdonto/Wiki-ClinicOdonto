---
title: "Consulta"
type: entidade
status: em-revisao
created: 2026-12-11
updated: 2026-12-14
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/, raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [entidade, consulta]
---

# Consulta

Atendimento de um paciente por um dentista, agendado por uma recepcionista. É a entidade central do domínio. [confirmado]

## Atributos
| Atributo | Observação |
|---|---|
| Data |  |
| Hora | horário no Minimundo; `hora` no MER; `horario` nas classes |
| Observações | sobre o atendimento |
| Status | agendada, confirmada, realizada ou cancelada (RN10) |

## Relacionamentos
- 1 [paciente](paciente.md), 1 [dentista](dentista.md) e 1 [recepcionista](recepcionista.md) que agendou
- 1 [pagamento](pagamento.md)
- N [equipamentos](equipamento.md), via [uso de equipamento](uso-equipamento.md)

## Onde aparece
| Fonte | Como aparece |
|---|---|
| Minimundo | sim |
| MER e relacional | Consulta |
| Diagrama de classes | Consulta (com `agendamento`) |
| MongoDB (Lab 02) | collection `Consultas`, com `pagamento` e `tratamento` embutidos |
| Esquema físico (políticas SQL e labs) | tabela `consultas` (`id_paciente`, `id_dentista`) |

## Regras de negócio e casos de uso
- Regras: [RN02](../regras-de-negocio/rn02-sem-conflito-de-horario-do-dentista.md), [RN03](../regras-de-negocio/rn03-consulta-com-paciente-dentista-e-recepcionista.md), [RN04](../regras-de-negocio/rn04-cada-consulta-gera-um-pagamento.md), [RN10](../regras-de-negocio/rn10-status-da-consulta.md), [RN11](../regras-de-negocio/rn11-horario-indisponivel.md)
- Casos de uso: [Cadastrar consulta](../casos-de-uso/cadastrar-consulta.md), [Alterar status da consulta](../casos-de-uso/alterar-status-da-consulta.md), [Reagendar consulta](../casos-de-uso/reagendar-consulta.md), [Registrar comparecimento](../casos-de-uso/registrar-comparecimento.md), [Registrar falta](../casos-de-uso/registrar-falta.md)

## Política de acesso
[`consultas`](../politicas/consultas.md)

## Pendências
C05 e C13 (comparação entre fontes em [Diagramas MER](diagramas-mer.md)), [P01](../pendencias/p01-quem-confirma-a-consulta.md), [P03](../pendencias/p03-status-de-falta-e-comparecimento.md)

## Fontes
- [Minimundo](../../raw/dominio/minimundo.md) · [Diagramas MER](diagramas-mer.md) · [Diagramas UML](../fontes/diagramas-uml.md) · [Relatório dos laboratórios](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf) · [Políticas SQL](../../raw/politicas/)

## Implementação no código do ZIP atual

- `Consulta` é entidade JPA na tabela `consultas`, com UUID, data, hora, observações, status e os campos UUID `idRecepcionista`, `idDentista` e `idPaciente`.
- O controlador expõe criação, listagem e busca por ID.
- Não há no controlador atual endpoints de reagendamento, alteração de status, comparecimento ou falta.
- Os vínculos com paciente, dentista e recepcionista são UUID simples, sem associações JPA explícitas na entidade.
- O campo `status` é `String`; não há enum nem validação de valores visível na entidade/serviço.
