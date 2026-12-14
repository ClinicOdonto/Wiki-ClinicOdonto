---
title: "Ator — Dentista"
type: ator
status: rascunho
created: 2026-12-11
updated: 2026-12-13
source: [raw/dominio/minimundo.md, raw/diagramas/diagrama-casos-de-uso.png, raw/diagramas/diagrama-de-classes.png, raw/politicas/]
tags: [ator, dentista, clinico]
---

# Ator — Dentista

## Papel
Profissional que **atende os pacientes por meio das consultas**. É vinculado a uma especialidade (ver **C12**). **[confirmado]** ([Minimundo](../../raw/dominio/minimundo.md))

## Dados cadastrais
CPF, nome, telefone, e-mail e CRO (número de registro profissional). **[confirmado]**

## Casos de uso
Consultar histórico odontológico, registrar prontuário, registrar evolução do tratamento, alterar prontuário, consultar agenda de atendimento e consultar histórico de consultas. **[confirmado]** ([Diagramas UML](../fontes/diagramas-uml.md))

## O que pode fazer no banco (RLS)
| Tabela | Permissão |
|---|---|
| [`especialidade`](../politicas/especialidade.md), [`categoria_equip`](../politicas/categoria-equip.md), [`equipamento`](../politicas/equipamento.md) | somente ler |
| [`pacientes`](../politicas/pacientes.md) | ler apenas pacientes que atende |
| [`consultas`](../politicas/consultas.md) | ler e atualizar apenas as próprias; não cria nem exclui |
| [`pagamento`](../politicas/pagamento.md) | ler apenas os das próprias consultas |
| [`consulta_equipamento`](../politicas/consulta-equipamento.md) | ler e registrar uso nas próprias consultas |
| [`prontuario`](../politicas/prontuario.md), [`documentos`](../politicas/documentos.md) | ler, criar e atualizar os de pacientes que atende; não exclui |
| [`dentistas`](../politicas/dentistas.md) | ler e atualizar apenas o próprio cadastro |

**[confirmado]** pelos scripts. "Pacientes que atende" = pacientes com ao menos uma consulta com este dentista.

## Nos laboratórios
- Primeiros dados enviados pelo Postman incluíram dentistas ([Lab 04](../labs/2026-09-23-backend.md)).
- Documentos de pacientes ([Lab 05](../labs/2026-10-21-object-storage.md)): só o dentista cria e altera.
- Collection `dentista` no MongoDB ([Lab 02](../labs/2026-08-26-modelagem-funcoes-politicas.md)).

## Pendências
- O dentista pode atualizar qualquer campo da própria consulta, incluindo data e horário. **[inferido]**

## Fontes
- [Minimundo](../../raw/dominio/minimundo.md) · [Diagramas UML](../fontes/diagramas-uml.md) · [Políticas RLS](../politicas/visao-geral.md)

## Implementação no código do ZIP atual

No backend atual existe a entidade `Dentista` e um controlador com criação, listagem e busca por ID. Não foram encontrados endpoints específicos de atualização/exclusão nem autorização por papel de dentista nos controladores. A autenticação JWT é global; a autorização funcional permanece pendente de confirmação em [P04](../pendencias/p04-rls-ativo-e-conexao-do-backend.md).
