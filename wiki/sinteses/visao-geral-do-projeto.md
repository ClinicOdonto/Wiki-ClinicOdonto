---
title: "Visão geral do ClinicOdonto"
type: sintese
status: rascunho
created: 2026-12-11
updated: 2026-12-13
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf, raw/diagramas/, raw/dominio/minimundo.md, raw/documentacao/documentacao-do-projeto.md, relato-historico-do-projeto]
tags: [clinicodonto, sistema, odontologia]
---

# Visão geral do ClinicOdonto

## Identificação
- **Projeto:** Sistema de Gerenciamento para Clínica Odontológica (ClinicOdonto). **[confirmado]**
- **Disciplina:** Banco de Dados II — 2026.2; **IFPB, Campus Esperança**, curso de Análise e Desenvolvimento de Sistemas. **[confirmado]**
- **Equipe:** Maria Isabel Feliciano de Melo, Júlia Maria Benjamin Araújo, Kamilly Vitoria de Andrade Medeiros e Camila Balbino da Silva. **[confirmado]**
- **Professor:** Hugo Feitosa de Figueirêdo. **[relatado]**
- **Natureza:** projeto acadêmico de backend e banco de dados; frontend não planejado nesta etapa. **[relatado]**

## Propósito
Informatizar os processos administrativos, financeiros e clínicos da clínica: pacientes, consultas, prontuários, pagamentos e equipamentos. **[confirmado]** ([Minimundo](../../raw/dominio/minimundo.md))

## Tecnologias
| Tecnologia | Uso | Evidência |
|---|---|---|
| Supabase / PostgreSQL | banco relacional, políticas, Storage | **[confirmado]** (Labs 01, 02, 05) |
| Neon | hospedagem do banco entre os Labs 02 e 04 | **[confirmado]** (ver **C01**) |
| MongoDB (Atlas) | modelagem orientada a documentos | **[confirmado]** (Lab 02) |
| Java + Spring Boot | backend em camadas | **[confirmado]** (Lab 04 em diante) |
| Redis | Cache-Aside descrito nos relatórios e classe de configuração presente | **[relatado historicamente]**; não comprovado como ativo no código atual (**P08**) |
| Caffeine | cache selecionado em `application.properties` e configurado para recepcionistas | **[confirmado no código atual]** |
| Supabase Storage via S3 | documentos | **[confirmado]** (Lab 05) |
| Postman | testes de endpoints | **[confirmado]** (Labs 04 e 05) |
| Row Level Security | políticas por perfil | **[confirmado]** (`raw/politicas/`) |
| Maven, Flyway, Supabase Auth | build, migrações, autenticação | Maven/Flyway no código; JWT do Supabase configurado no backend. Migração V1 vazia (**P07**) |
| Lucidchart | diagramas UML | **[confirmado]** |

**Atenção:** uma tecnologia na lista não significa funcionalidade concluída.

## Perfis de acesso
- **Recepcionista** e **Dentista**, os dois atores do [diagrama de casos de uso](../fontes/diagramas-uml.md). **[confirmado]**
- "Administradora" aparece junto de Recepcionista nos diagramas de sequência (**C08**). **[pendente]**

## Entidades e regras
Ver [Modelo de domínio](../entidades/modelo-de-dominio.md), [Diagramas MER](../entidades/diagramas-mer.md) e [Requisitos](../requisitos/visao-geral.md).

Regras citadas nas fontes:
- CPF duplicado de paciente é rejeitado. **[confirmado]** (diagrama de sequência de cadastro)
- Dentista não pode ter duas consultas no mesmo horário. **[confirmado]** (diagramas de sequência de agendamento e de atividade)
- Cada consulta gera um pagamento. **[confirmado]** (Minimundo)
- Histórico de consultas, faltas e cancelamentos. **[confirmado]** em parte (casos de uso: registrar falta e comparecimento)
- Acesso restrito conforme o perfil autenticado. **[confirmado]** pelas [políticas RLS](../politicas/visao-geral.md)

## Onde encontrar cada coisa
[Atores](../atores/visao-geral.md) · [Casos de uso](../casos-de-uso/cadastrar-consulta.md) · [Requisitos](../requisitos/visao-geral.md) · [Entidades](../entidades/modelo-de-dominio.md) · [Regras de negócio](../regras-de-negocio/rn01-cpf-unico-de-paciente.md) · [Políticas](../politicas/visao-geral.md) · [Pendências](../pendencias/visao-geral.md) · [Fontes](../fontes/visao-geral.md) · [Glossário](../glossario/glossario.md)

## Linha do tempo
[Lab 01](../labs/2026-08-12-supabase-postgresql.md) → [02](../labs/2026-08-26-modelagem-funcoes-politicas.md) → [03](../labs/2026-09-09-escalabilidade.md) → [04](../labs/2026-09-23-backend.md) → [05](../labs/2026-10-21-object-storage.md) → [06](../labs/2026-11-04-cap-acid-base.md) → [07](../labs/2026-12-llm-wiki.md)

## Estado observado no ZIP da aplicação

O backend valida JWT do Supabase Auth e exige autenticação para todas as rotas, mas não foram localizadas regras de autorização por perfil. O cache selecionado na configuração atual é Caffeine; Redis está declarado, mas não há registro explícito da classe `RedisConfig`. O controle otimista de `Recepcionista` possui campo `@Version` e tratador HTTP 409, mas o getter usado pelo serviço está incompleto (P09). Ver [Arquitetura backend](arquitetura-backend.md).

## Fontes e lacunas
Ver [Fontes](../fontes/visao-geral.md) e [Pendências e contradições](../pendencias/visao-geral.md). Não inserir dados reais de pacientes.

## Implementação no código do ZIP atual

O ZIP da aplicação contém um backend REST Spring Boot com entidades e controladores para pacientes, dentistas, recepcionistas, consultas, pagamentos, prontuários, documentos, equipamentos, categorias, especialidades e associação consulta–equipamento. A cobertura é desigual: por exemplo, recepcionistas possuem operações CRUD, enquanto pacientes, consultas, pagamentos e prontuários possuem conjuntos menores de operações. A síntese detalhada de rotas, segurança e configuração está em [Arquitetura backend](arquitetura-backend.md).

A aplicação configura autenticação JWT do Supabase para todas as rotas. Não foi encontrada autorização por papel no backend. A documentação de RLS baseada nos scripts SQL deve ser lida separadamente até que a integração efetiva com o banco seja confirmada em [P04](../pendencias/p04-rls-ativo-e-conexao-do-backend.md).

A revisão do código foi estática. Nenhum build, teste, conexão com banco ou serviço externo foi executado.
