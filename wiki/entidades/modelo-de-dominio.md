---
title: "Modelo de domínio e entidades"
type: sintese
status: em-revisao
created: 2026-12-11
updated: 2026-12-14
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf, raw/politicas/]
tags: [dominio, entidades, er]
---

# Modelo de domínio e entidades

Base: o [Minimundo](../../raw/dominio/minimundo.md), cruzado com o [diagramas MER](diagramas-mer.md), o [diagrama de classes](../fontes/diagramas-uml.md), o [Lab 02](../labs/2026-08-26-modelagem-funcoes-politicas.md) e as [políticas SQL](../politicas/visao-geral.md).

## Páginas das entidades
- [Paciente](paciente.md)
- [Dentista](dentista.md)
- [Recepcionista](recepcionista.md)
- [Especialidade](especialidade.md)
- [Consulta](consulta.md)
- [Pagamento](pagamento.md)
- [Prontuário](prontuario.md)
- [Equipamento](equipamento.md)
- [Categoria de equipamento](categoria-equipamento.md)
- [Uso de equipamento](uso-equipamento.md)
- [Documento](documento.md)

## Entidades por fonte
| Entidade | Minimundo | MER e relacional | Classes | MongoDB | Políticas SQL |
|---|---|---|---|---|---|
| Paciente | sim | sim | sim | collection | `pacientes` |
| Dentista | sim | sim | sim | collection | `dentistas` |
| Recepcionista | sim | sim | sim | collection | `recepcionistas` |
| Especialidade | sim | sim | sim | — | `especialidade` |
| Consulta | sim | sim | sim | collection | `consultas` |
| Pagamento | sim | sim | sim | embutido em Consultas | `pagamento` |
| Prontuário | sim | sim | sim | collection | `prontuario` |
| Equipamento | sim | sim | **não** | **não** | `equipamento` |
| Categoria de equipamento | sim | sim | **não** | **não** | `categoria_equip` |
| Uso de equipamento | sim | sim (`utiliza`) | **não** | **não** | `consulta_equipamento` |
| Documento | não | **não** | não | não | `documentos` |
| Agendamento | não | não | só como tipo de atributo | não | não |
| Procedimento | não | não | não | não | não |

## Atributos
Os atributos do Minimundo coincidem com os do MER (ver a página do esquema). Diferenças de nome: `data_nasc` × `dataNascimento`, `forma_pag` × `formaPagamento`, `hora` × `horario`.
- **Paciente:** CPF, nome, data de nascimento, telefone, e-mail, endereço (e `status` nas classes).
- **Dentista:** CPF, nome, telefone, e-mail, CRO.
- **Recepcionista:** CPF, nome, telefone, e-mail.
- **Especialidade:** nome (descrição nas classes e no MER).
- **Consulta:** data, hora, observações, status.
- **Pagamento:** valor, data, forma, status.
- **Prontuário (registro):** data, diagnóstico, tratamento, observações.
- **Equipamento:** identificação própria, nome, marca, custo, data de validade; **categoria:** exemplos no Minimundo (descrição no MER); **uso:** data de uso.

## Valores de domínio (Minimundo)
- **Status da consulta:** agendada, confirmada, realizada, cancelada.
- **Status do pagamento (exemplos):** pago, pendente, cancelado.
- **Forma de pagamento (exemplos):** PIX, cartão de crédito, cartão de débito, dinheiro.
- **Categoria de equipamento (exemplos):** cirúrgicos, esterilização, radiológicos, instrumentais.

## Relacionamentos
Os diagramas ER (conceitual, relacional e o derivado do Minimundo) ficam em um só lugar: [Diagramas MER](diagramas-mer.md). Cardinalidades do Minimundo: paciente 1:N consultas e prontuário; dentista 1:N consultas; recepcionista 1:N consultas; consulta 1:1 pagamento; consulta N:N equipamento (com data de uso).

## Divergências
Divergências entre fontes sobre cardinalidades e chaves (**C04**, **C05**, **C12** e **C13**) estão resumidas em [Diagramas MER](diagramas-mer.md); entidades ausentes em algum modelo (**C06**) ficam em [Histórico de questões documentais](../historico/questoes-documentais/c06-entidades-ausentes-em-algum-modelo.md) e as pendências ativas em [Pendências e melhorias futuras](../pendencias/visao-geral.md).

## Fontes
- [Minimundo](../../raw/dominio/minimundo.md) · [Diagramas MER](diagramas-mer.md) · [Diagramas UML](../fontes/diagramas-uml.md) · [Relatório, Lab 02](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf)
