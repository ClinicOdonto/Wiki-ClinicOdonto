---
title: "Requisitos funcionais e não funcionais"
type: sintese
status: em-revisao
created: 2026-12-11
updated: 2026-12-13
source: [raw/documentacao/documentacao-do-projeto.md, projeto ClinicaOdontologica.zip]
tags: [requisitos, rf, rnf, cobertura]
---

# Requisitos

A documentação acadêmica apresenta os requisitos como aspectos que podem ser contemplados. A tabela abaixo cruza esses requisitos com os controladores e serviços encontrados no ZIP atual. "Parcial" significa que há alguma operação relacionada, não que o requisito esteja integralmente atendido.

## Requisitos funcionais

| Código | Requisito | Evidência no backend atual | Cobertura observada |
|---|---|---|---|
| [RF01](rf01-cadastro-de-pacientes.md) | Cadastro e gerenciamento de pacientes | Criar, listar e buscar por nome. | Parcial: sem atualização/exclusão no controlador. |
| [RF02](rf02-cadastro-de-dentistas-e-funcionarios.md) | Cadastro e gerenciamento de dentistas e funcionários | Dentista: criar/listar/buscar por ID. Recepcionista: CRUD. | Parcial: não há módulo/fluxo geral de funcionários ou administrador. |
| [RF03](rf03-agendamento-e-consultas.md) | Agendamento e gerenciamento de consultas | Criar, listar e buscar consulta. | Parcial: sem rotas de reagendamento, alteração de status, confirmação, falta ou comparecimento. |
| [RF04](rf04-procedimentos-odontologicos.md) | Registro e acompanhamento de procedimentos odontológicos | Prontuário possui diagnóstico/tratamento; há associação consulta–equipamento. | Parcial: não há módulo de catálogo/execução de procedimentos odontológicos. |
| [RF05](rf05-prontuario.md) | Gerenciamento do prontuário dos pacientes | Criar, listar e buscar prontuário; upload de documentos associado. | Parcial: sem atualização/exclusão ou histórico filtrado por paciente no controlador. |
| [RF06](rf06-autenticacao-e-controle-de-acesso.md) | Autenticação e controle de acesso | Resource Server JWT Supabase; todas as rotas exigem autenticação. | Parcial: autorização por papel/perfil não demonstrada. |
| [RF07](rf07-consulta-e-visualizacao-de-informacoes.md) | Consultas e visualização de informações | Endpoints de listagem e busca existem em vários módulos. | Parcial: filtros e visões específicas descritas nos casos de uso não estão integralmente expostos. |
| [RF08](rf08-relatorios.md) | Geração de relatórios | Não foram encontrados controladores/serviços de relatórios. | Sem evidência no código analisado. |
| [RF09](rf09-regras-de-negocio.md) | Aplicação das regras de negócio da clínica | Há validações pontuais, como vínculo paciente–prontuário no upload. | Parcial: várias regras documentadas não aparecem implementadas nos serviços atuais. |

## Requisitos não funcionais

Os requisitos não funcionais continuam registrados em [Requisitos não funcionais](requisitos-nao-funcionais.md). A análise do código confirma o uso de Spring Security/JWT, JPA, PostgreSQL, cache Caffeine e integração S3. Isso não comprova, por si só, atendimento completo a requisitos de segurança, disponibilidade, desempenho, backup ou escalabilidade.

## Critério de leitura

- **Confirmado no código:** existe classe, rota ou configuração correspondente.
- **Parcial:** existe implementação relacionada, mas não cobre todo o requisito.
- **Sem evidência:** não foi encontrado componente correspondente no ZIP.
- A análise não executou a aplicação nem testes automatizados; não representa homologação funcional.

## Fontes
- [Documentação do projeto](../../raw/documentacao/documentacao-do-projeto.md).
- [Arquitetura backend](../sinteses/arquitetura-backend.md).
- Projeto `ClinicaOdontologica.zip`.
