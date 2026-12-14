---
title: "Paciente"
type: entidade
status: em-revisao
created: 2026-12-11
updated: 2026-12-14
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/, raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [entidade, paciente]
---

# Paciente

Pessoa atendida pela clínica; base das consultas, dos prontuários e dos documentos. [confirmado]

## Atributos
| Atributo | Observação |
|---|---|
| CPF | identificador pessoal; único (ver RN01) |
| Nome completo |  |
| Data de nascimento | `data_nasc` no MER; `dataNascimento` nas classes |
| Telefone |  |
| E-mail |  |
| Endereço |  |
| Status | só no diagrama de classes |

## Relacionamentos
- 1 paciente : N [consultas](consulta.md)
- 1 paciente : N registros de [prontuário](prontuario.md)
- 1 paciente : N [documentos](documento.md) (coluna `id_paciente`)

## Onde aparece
| Fonte | Como aparece |
|---|---|
| Minimundo | sim |
| MER e relacional | Paciente |
| Diagrama de classes | Paciente (com `status`) |
| MongoDB (Lab 02) | collection `Paciente`, referenciada por `paciente_id` |
| Esquema físico (políticas SQL e labs) | tabela `pacientes` |

## Regras de negócio e casos de uso
- Regras: [RN01](../regras-de-negocio/rn01-cpf-unico-de-paciente.md), [RN07](../regras-de-negocio/rn07-dentista-acessa-so-o-que-e-seu.md)
- Casos de uso: [Cadastrar paciente](../casos-de-uso/cadastrar-paciente.md), [Consultar histórico odontológico](../casos-de-uso/consultar-historico-odontologico.md)

## Política de acesso
[`pacientes`](../politicas/pacientes.md)

## Pendências
C04 (múltiplos registros de prontuário confirmados no Minimundo e em [Diagramas MER](diagramas-mer.md)), [C15](../historico/questoes-documentais/c15-nomes-logicos-e-fisicos.md)

## Fontes
- [Minimundo](../../raw/dominio/minimundo.md) · [Diagramas MER](diagramas-mer.md) · [Diagramas UML](../fontes/diagramas-uml.md) · [Relatório dos laboratórios](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf) · [Políticas SQL](../../raw/politicas/)

## Implementação no código do ZIP atual

- `Paciente` é entidade JPA na tabela `pacientes`, com UUID, CPF, nome, data de nascimento, telefone, e-mail e endereço.
- `PacienteController` expõe `POST /pacientes`, `GET /pacientes` e `GET /pacientes/{nome}`. Não há endpoints de atualização ou exclusão no controlador atual.
- O cadastro/listagem são encaminhados a `PacienteService`; a listagem retorna `PacienteGetDTO`.
- A busca é por nome, não por ID.
- A entidade não declara relacionamento JPA direto com consulta ou prontuário; os vínculos aparecem como UUID nas demais entidades.
