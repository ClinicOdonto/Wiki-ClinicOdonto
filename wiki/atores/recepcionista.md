---
title: "Ator — Recepcionista"
type: ator
status: rascunho
created: 2026-12-11
updated: 2026-12-13
source: [raw/dominio/minimundo.md, raw/diagramas/diagrama-casos-de-uso.png, raw/diagramas/diagrama-de-classes.png, raw/politicas/, raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [ator, recepcionista, administrativo]
---

# Ator — Recepcionista

## Papel
Responsável pelo **agendamento das consultas** e pelo **registro dos pagamentos**. **[confirmado]** ([Minimundo](../../raw/dominio/minimundo.md))

## Dados cadastrais
CPF, nome, telefone e e-mail. **[confirmado]** Cada consulta guarda a recepcionista que a agendou, e cada pagamento guarda a que o registrou (relação *registra* do [MER](../entidades/diagramas-mer.md)).

## Casos de uso
Cadastrar consulta, alterar status da consulta, reagendar consulta (os dois primeiros e o reagendamento exigem verificar a disponibilidade do dentista), registrar comparecimento, registrar falta, consultar agenda de atendimento e consultar histórico de consultas. **[confirmado]** ([Diagramas UML](../fontes/diagramas-uml.md))

## O que pode fazer no banco (RLS)
| Tabela | Permissão |
|---|---|
| [`pacientes`](../politicas/pacientes.md), [`dentistas`](../politicas/dentistas.md), [`especialidade`](../politicas/especialidade.md), [`categoria_equip`](../politicas/categoria-equip.md), [`equipamento`](../politicas/equipamento.md), [`consultas`](../politicas/consultas.md), [`pagamento`](../politicas/pagamento.md) | criar, ler, atualizar e excluir |
| [`prontuario`](../politicas/prontuario.md), [`documentos`](../politicas/documentos.md), [`consulta_equipamento`](../politicas/consulta-equipamento.md) | somente ler |
| [`recepcionistas`](../politicas/recepcionistas.md) | ler e atualizar apenas o próprio cadastro |

**[confirmado]** pelos scripts. Os comentários dos scripts chamam este perfil de "Recepcionista (ADM)".

## Nos laboratórios
- Primeiros dados enviados ao banco pelo Postman incluíram recepcionistas ([Lab 04](../labs/2026-09-23-backend.md)).
- É a entidade escolhida para o **bloqueio otimista** (`@Version`) e para o cache do `GET /recepcionistas` ([Lab 06](../labs/2026-11-04-cap-acid-base.md); ver [decisão](../decisoes/bloqueio-otimista-recepcionista.md)).
- Collection `Recepcionista` no MongoDB ([Lab 02](../labs/2026-08-26-modelagem-funcoes-politicas.md)).

## Pendências
- Quem cadastra recepcionistas, já que a política só permite ao próprio usuário ler e atualizar o seu registro. **[pendente]**
- Relação com o "Administrador": ver [Administrador](administrador.md).

## Fontes
- [Minimundo](../../raw/dominio/minimundo.md) · [Diagramas UML](../fontes/diagramas-uml.md) · [Políticas RLS](../politicas/visao-geral.md) · [Relatório](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf)

## Implementação no código do ZIP atual

No backend atual existe a entidade `Recepcionista` e um controlador com criação, listagem, busca por ID, atualização e exclusão. O backend exige JWT, mas não foi encontrada restrição que garanta que somente um usuário com perfil de recepcionista execute essas operações. A matriz de permissões RLS documentada é tratada separadamente em [P04](../pendencias/p04-rls-ativo-e-conexao-do-backend.md).
