---
title: "Recepcionista"
type: entidade
status: em-revisao
created: 2026-12-11
updated: 2026-12-13
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/, raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf, projeto ClinicaOdontologica.zip]
tags: [entidade, recepcionista]
---

# Recepcionista

Funcionária que agenda consultas e registra pagamentos, conforme o minimundo e as regras documentadas.

## Atributos do modelo conceitual

| Atributo | Observação |
|---|---|
| CPF | Identificação da recepcionista |
| Nome | Nome da funcionária |
| Telefone | Contato |
| E-mail | Contato |

## Campos da entidade Java no ZIP atual

| Campo | Tipo/observação |
|---|---|
| `id` | `UUID`, chave primária gerada |
| `cpf` | `String` |
| `nome` | `String` |
| `telefone` | `String` |
| `email` | `String` |
| `usuarioId` | `UUID` |
| `versao` | `Long`, anotado com `@Version` |

A entidade está mapeada para a tabela `recepcionistas`. O campo `versao` está relacionado ao controle de concorrência otimista, mas o getter `getVersion()` presente no arquivo enviado está sem retorno; ver [P09](../pendencias/p09-getversion-da-recepcionista.md).

## Relacionamentos no modelo

- 1 recepcionista : N [consultas](consulta.md) que agendou.
- 1 recepcionista : N [pagamentos](pagamento.md) que registrou (relação *registra* do MER).

## Onde aparece

| Fonte | Como aparece |
|---|---|
| Minimundo | sim |
| MER e relacional | Recepcionista (grafado "Recpcionista") |
| Diagrama de classes | Recepcionista |
| MongoDB (Lab 02) | collection `Recepcionista`, referenciada por `recepcionista_id` |
| Esquema físico e aplicação | tabela `recepcionistas` |

## API atual

O controlador expõe `POST /recepcionistas`, `GET /recepcionistas`, `GET /recepcionistas/{id}`, `PUT /recepcionistas/{id}` e `DELETE /recepcionistas/{id}`. As rotas exigem autenticação JWT pela configuração global; não foi localizada autorização específica por papel para cada operação.

## Política de acesso

[`recepcionistas`](../politicas/recepcionistas.md)

## Pendências relacionadas

- [P04 — autorização por perfil](../pendencias/p04-rls-ativo-e-conexao-do-backend.md): endpoint de cadastro existe, mas o papel autorizado a utilizá-lo não está definido no backend.
- [P09](../pendencias/p09-getversion-da-recepcionista.md): getter usado na comparação de versão está incompleto.
- [P08](../pendencias/p08-cache-redis-na-configuracao-atual.md): tecnologia de cache selecionada na configuração atual.

## Fontes

[Minimundo](../../raw/dominio/minimundo.md) · [Diagramas MER](diagramas-mer.md) · [Diagramas UML](../fontes/diagramas-uml.md) · [Relatório dos laboratórios](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf) · código do pacote `Recepcionista`.
