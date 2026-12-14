---
title: "Índice da LLM Wiki — ClinicOdonto"
type: indice
status: estavel
created: 2026-12-11
updated: 2026-12-14
tags: [clinicodonto, indice]
---

# Índice — ClinicOdonto

## Estado da implementação (ZIP analisado em 13/12/2026)

A Wiki foi cruzada com o código da aplicação. A análise estática, sem execução de build ou testes, está resumida em [Arquitetura backend](sinteses/arquitetura-backend.md). As lacunas e verificações técnicas estão em [Pendências](pendencias/visao-geral.md), com foco em melhorias funcionais, segurança, manutenção do schema, decisão sobre cache e uma inconsistência no getter de versão da Recepcionista.

## Visão do projeto
- [Visão geral do ClinicOdonto](sinteses/visao-geral-do-projeto.md)
- [Glossário](glossario/glossario.md)
- [Organização da Wiki](sinteses/organizacao-da-wiki.md)

## Atores
- [Visão geral dos atores](atores/visao-geral.md)
- [Ator — Administrador](atores/administrador.md)
- [Ator — Dentista](atores/dentista.md)
- [Ator — Recepcionista](atores/recepcionista.md)

## Casos de uso
- [Alterar prontuário](casos-de-uso/alterar-prontuario.md)
- [Alterar status da consulta](casos-de-uso/alterar-status-da-consulta.md)
- [Cadastrar consulta](casos-de-uso/cadastrar-consulta.md)
- [Cadastrar paciente](casos-de-uso/cadastrar-paciente.md)
- [Consultar agenda de atendimento](casos-de-uso/consultar-agenda-de-atendimento.md)
- [Consultar histórico de consultas](casos-de-uso/consultar-historico-de-consultas.md)
- [Consultar histórico odontológico](casos-de-uso/consultar-historico-odontologico.md)
- [Reagendar consulta](casos-de-uso/reagendar-consulta.md)
- [Registrar comparecimento](casos-de-uso/registrar-comparecimento.md)
- [Registrar evolução do tratamento](casos-de-uso/registrar-evolucao-do-tratamento.md)
- [Registrar falta](casos-de-uso/registrar-falta.md)
- [Registrar prontuário](casos-de-uso/registrar-prontuario.md)
- [Verificar disponibilidade](casos-de-uso/verificar-disponibilidade.md)

## Requisitos
- [Visão geral dos requisitos](requisitos/visao-geral.md)
- [Requisitos não funcionais](requisitos/requisitos-nao-funcionais.md)
- [RF01 — Cadastro e gerenciamento de pacientes](requisitos/rf01-cadastro-de-pacientes.md)
- [RF02 — Cadastro e gerenciamento de dentistas e funcionários](requisitos/rf02-cadastro-de-dentistas-e-funcionarios.md)
- [RF03 — Agendamento e gerenciamento de consultas](requisitos/rf03-agendamento-e-consultas.md)
- [RF04 — Registro e acompanhamento de procedimentos odontológicos](requisitos/rf04-procedimentos-odontologicos.md)
- [RF05 — Gerenciamento do prontuário dos pacientes](requisitos/rf05-prontuario.md)
- [RF06 — Autenticação e controle de acesso](requisitos/rf06-autenticacao-e-controle-de-acesso.md)
- [RF07 — Consultas e visualização de informações](requisitos/rf07-consulta-e-visualizacao-de-informacoes.md)
- [RF08 — Geração de relatórios](requisitos/rf08-relatorios.md)
- [RF09 — Aplicação das regras de negócio da clínica](requisitos/rf09-regras-de-negocio.md)

## Entidades e modelo de dados
- [Modelo de domínio e entidades](entidades/modelo-de-dominio.md)
- [Diagramas MER (conceitual, relacional e do Minimundo)](entidades/diagramas-mer.md)
- [Categoria de equipamento](entidades/categoria-equipamento.md)
- [Consulta](entidades/consulta.md)
- [Dentista](entidades/dentista.md)
- [Documento](entidades/documento.md)
- [Equipamento](entidades/equipamento.md)
- [Especialidade](entidades/especialidade.md)
- [Paciente](entidades/paciente.md)
- [Pagamento](entidades/pagamento.md)
- [Prontuário](entidades/prontuario.md)
- [Recepcionista](entidades/recepcionista.md)
- [Uso de equipamento](entidades/uso-equipamento.md)

## Regras de negócio
- [RN01 — CPF único de paciente](regras-de-negocio/rn01-cpf-unico-de-paciente.md)
- [RN02 — Sem conflito de horário do dentista](regras-de-negocio/rn02-sem-conflito-de-horario-do-dentista.md)
- [RN03 — Consulta com paciente, dentista e recepcionista](regras-de-negocio/rn03-consulta-com-paciente-dentista-e-recepcionista.md)
- [RN04 — Cada consulta gera um pagamento](regras-de-negocio/rn04-cada-consulta-gera-um-pagamento.md)
- [RN05 — Pagamento registrado pela recepcionista](regras-de-negocio/rn05-pagamento-registrado-pela-recepcionista.md)
- [RN06 — Só o dentista escreve no prontuário](regras-de-negocio/rn06-so-o-dentista-escreve-no-prontuario.md)
- [RN07 — Dentista acessa só o que é seu](regras-de-negocio/rn07-dentista-acessa-so-o-que-e-seu.md)
- [RN08 — Recepcionista administra cadastros e agenda](regras-de-negocio/rn08-recepcionista-administra-cadastros-e-agenda.md)
- [RN09 — Uso de equipamento registrado pelo dentista](regras-de-negocio/rn09-uso-de-equipamento-registrado-pelo-dentista.md)
- [RN10 — Status da consulta](regras-de-negocio/rn10-status-da-consulta.md)
- [RN11 — Horário indisponível](regras-de-negocio/rn11-horario-indisponivel.md)

## Políticas de acesso (RLS)
- [Visão geral das políticas](politicas/visao-geral.md)
- [Políticas — tabela categoria_equip](politicas/categoria-equip.md)
- [Políticas — tabela consulta_equipamento](politicas/consulta-equipamento.md)
- [Políticas — tabela consultas](politicas/consultas.md)
- [Políticas — tabela dentistas](politicas/dentistas.md)
- [Políticas — tabela documentos](politicas/documentos.md)
- [Políticas — tabela equipamento](politicas/equipamento.md)
- [Políticas — tabela especialidade](politicas/especialidade.md)
- [Políticas — tabela pacientes](politicas/pacientes.md)
- [Políticas — tabela pagamento](politicas/pagamento.md)
- [Políticas — tabela prontuario](politicas/prontuario.md)
- [Políticas — tabela recepcionistas](politicas/recepcionistas.md)

## Laboratórios
Cada laboratório tem seu resumo e as páginas ligadas a ele.

### Laboratório 1 — Supabase e políticas de segurança (12/08/2026)
- [Resumo do laboratório](labs/2026-08-12-supabase-postgresql.md)
- [Banco de dados e segurança no ClinicOdonto](sinteses/banco-de-dados-e-seguranca.md)

### Laboratório 2 — Modelagem de dados (26/08/2026)
- [Resumo do laboratório](labs/2026-08-26-modelagem-funcoes-politicas.md)
- [Diagramas MER — conceitual, relacional e do Minimundo](entidades/diagramas-mer.md)
- [Modelagem orientada a documentos (MongoDB)](sinteses/modelagem-documentos-mongodb.md)
- [Decisão — Modelagem MongoDB: embutir × referenciar](decisoes/modelagem-mongodb-embutir-vs-referenciar.md)

### Laboratório 3 — Escalabilidade (09/09/2026)
- [Resumo do laboratório](labs/2026-09-09-escalabilidade.md)
- [Escalabilidade de bancos de dados](sinteses/escalabilidade.md)

### Laboratório 4 — Backend e Cache-Aside (23/09/2026)
- [Resumo do laboratório](labs/2026-09-23-backend.md)
- [Cache-Aside](sinteses/cache-aside.md)
- [Decisão — Cache-Aside com Redis](decisoes/cache-aside-redis.md)
- [Arquitetura backend do ClinicOdonto](sinteses/arquitetura-backend.md)

### Laboratório 5 — Object Storage (21/10/2026)
- [Resumo do laboratório](labs/2026-10-21-object-storage.md)
- [Armazenamento de documentos no ClinicOdonto](sinteses/armazenamento-de-documentos.md)
- [Decisão — Migração do Neon para o Supabase](decisoes/migracao-neon-supabase.md)

### Laboratório 6 — CAP, ACID e BASE (04/11/2026)
- [Resumo do laboratório](labs/2026-11-04-cap-acid-base.md)
- [CAP, ACID e BASE](sinteses/cap-acid-base.md)
- [Controle de concorrência otimista](sinteses/concorrencia-otimista.md)
- [Decisão — Bloqueio otimista em Recepcionista](decisoes/bloqueio-otimista-recepcionista.md)

### Laboratório 7 — LLM Wiki (OKF) (11/12/2026)
- [Resumo do laboratório](labs/2026-12-llm-wiki.md)
- [Organização da Wiki](sinteses/organizacao-da-wiki.md)

## Pendências e melhorias futuras
- [Visão geral das pendências](pendencias/visao-geral.md)
- [P01 — Quem confirma a consulta](pendencias/p01-quem-confirma-a-consulta.md)
- [P02 — Estoque de equipamentos (opcional)](pendencias/p02-estoque-de-equipamentos.md)
- [P03 — Status de falta e comparecimento](pendencias/p03-status-de-falta-e-comparecimento.md)
- [P04 — Segurança, RLS e autorização por perfil](pendencias/p04-rls-ativo-e-conexao-do-backend.md)
- [P07 — Estratégia de schema e Flyway](pendencias/p07-estrategia-de-schema-e-flyway.md)
- [P08 — Decisão sobre a tecnologia de cache](pendencias/p08-cache-redis-na-configuracao-atual.md)
- [P09 — Método getVersion da Recepcionista](pendencias/p09-getversion-da-recepcionista.md)
- [Histórico de questões documentais](historico/questoes-documentais.md)

## Fontes
- [Inventário de fontes](fontes/visao-geral.md)
- [Diagramas UML do ClinicOdonto](fontes/diagramas-uml.md)
- [Fonte — Documentação do projeto (RF e RNF)](fontes/documentacao-do-projeto.md)
- [Fonte — MER conceitual e modelo relacional](fontes/mer-e-modelo-relacional.md)
- [Fonte — Minimundo](fontes/minimundo.md)
- [Fonte — Políticas SQL (RLS)](fontes/politicas-sql.md)
- [Fonte — Relato histórico do projeto](fontes/relato-historico-do-projeto.md)
- [Fonte — Relatório dos laboratórios](fontes/relatorio-dos-laboratorios.md)

## Como interpretar
Cada afirmação traz uma etiqueta de evidência: **[confirmado]** (fonte primária em `raw/`), **[relatado]** (relato da equipe sem fonte anexada), **[inferido]** (interpretação) e **[pendente]** (precisa de confirmação). As questões documentais já esclarecidas ou sem impacto direto na evolução do software ficam em [Histórico de questões documentais](historico/questoes-documentais.md). Tópico estudado não é funcionalidade implementada.
