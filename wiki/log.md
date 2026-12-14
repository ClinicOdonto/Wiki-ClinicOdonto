---
title: "Registro de alterações"
type: registro
status: estavel
created: 2026-12-11
updated: 2026-12-14
tags: [registro]
---

# Registro de alterações

## [2026-12-11] criação | estrutura inicial
- Estrutura OKF criada com laboratórios, conceitos, arquitetura e decisões.

## [2026-12-11] ingestão | relatório dos laboratórios (Labs 01 a 07)
- Fonte: `raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf`.
- Páginas de laboratório reescritas; criados o Lab 06 e o Lab 07.
- Contradições C01 a C03 registradas, sem escolher versão.

## [2026-12-11] ingestão | diagramas UML
- Casos de uso, classes, atividade e duas sequências arquivados como imagens separadas em `raw/diagramas/`. O PDF original foi removido a pedido da equipe.
- Contradições C06, C08 e C09 registradas.

## [2026-12-11] ingestão | Minimundo e documentação do projeto (RF e RNF)
- Fontes: `raw/dominio/minimundo.md` e `raw/documentacao/documentacao-do-projeto.md` (transcrições).
- O Documento de Visão **não** foi ingerido (instrução da equipe).

## [2026-12-11] ingestão | MER conceitual e modelo relacional
- Fontes: `raw/diagramas/mer-conceitual.png` e `raw/diagramas/modelo-relacional.png`.
- Contradições C12 a C15 registradas; a dúvida sobre quem registra o pagamento foi respondida (C07).

## [2026-12-11] ingestão | políticas SQL (RLS)
- Fonte: 12 scripts em `raw/politicas/`.
- Uma página por tabela descreve as 38 políticas. Contradição C16 registrada; pendência P04 aberta.

## [2026-12-11] reorganização | estrutura em português
- A wiki foi reorganizada em pastas por tipo: `atores/`, `casos-de-uso/`, `requisitos/`, `entidades/`, `regras-de-negocio/`, `politicas/`, `sinteses/`, `decisoes/`, `pendencias/`, `fontes/` e `glossario/`. A pasta `labs/` ficou como estava.
- `sources/` virou `raw/`, `templates/` virou `modelos/`, `KNOWLEDGE.md` virou `CLAUDE.md` e foi criado o `GEMINI.md`.
- Criados: 11 entidades, 13 casos de uso, 11 regras de negócio, 9 requisitos funcionais e 1 de não funcionais, 22 pendências (uma por página), 6 fontes e o glossário.
- Tipos, status e etiquetas de evidência passaram para o português. As contradições C1 a C9 passaram a ser escritas C01 a C09.
- Criado `tools/revisar_wiki.py` para a revisão (lint).

## [2026-12-11] limpeza | pastas e arquivos sem função
- Removidos `.idea/` (arquivos da IDE) e `.obsidian/workspace.json` (estado pessoal da tela), que já constam do `.gitignore`.
- Removidos os modelos de ator, fonte e política de `modelos/`: restam os de caso de uso, entidade, pendência, regra de negócio, requisito, laboratório, decisão e síntese.

## [2026-12-13] revisão | cruzamento com o código atual
- Fonte: `ClinicaOdontologica.zip`.
- Atualizada a síntese de arquitetura com tecnologias, configuração, segurança, endpoints e componentes de cache observados no código.
- Atualizadas as páginas de entidades para distinguir o modelo conceitual das classes e operações implementadas.
- Atualizada a cobertura dos requisitos funcionais e a visão de atores, diferenciando autenticação JWT de autorização por perfil.
- Atualizada a documentação do upload de documentos e do cache.
- Registradas P07 a P10: estratégia Flyway/schema, ativação do Redis, método `getVersion()` e confirmação sobre schemas na pasta `tools/`.
- A pasta `tools/` foi inspecionada: `revisar_wiki.py` está presente; nenhum arquivo foi modificado.
- Revisão estática: lint da Wiki executado. Build, testes automatizados, serviços externos e banco de dados não foram executados/acessados.


## [2026-12-13] revisão | limpeza de pendências e histórico
- C01 foi retirado das pendências: a migração Neon → Supabase está registrada como decisão concluída.
- C02 foi retirado das pendências: a divergência de TTL entre trechos do relatório é histórica e não demanda implementação por si só.
- C03 e demais questões documentais/resolvidas foram arquivadas fora da lista ativa.
- P05 foi incorporada à P04 para consolidar a questão de autorização por perfil e cadastro de recepcionistas.
- A lista ativa foi reduzida a melhorias funcionais, segurança, decisões de arquitetura/manutenção e inconsistências técnicas com impacto identificável. Itens opcionais foram explicitamente classificados como dependentes de escopo/decisão.
- Nenhum arquivo do projeto Java foi alterado.

## [2026-12-14] ingestão | Minimundo (`raw/dominio/minimundo.md`)
- Atualizada `wiki/fontes/minimundo.md` (`status: estavel`) com data da transcrição, autoria, detalhamento de entidades, atributos, valores de domínio, relacionamentos e lista de páginas dependentes.
- Revisadas e atualizadas `wiki/entidades/modelo-de-dominio.md`, entidades do domínio (`paciente.md`, `dentista.md`, `especialidade.md`, `consulta.md`, `pagamento.md`, `prontuario.md`, `equipamento.md`, `categoria-equipamento.md`), regras (`rn04` e `rn05`) e `wiki/glossario/glossario.md` para refletir fielmente `raw/dominio/minimundo.md`.
- Corrigidos os 22 links quebrados que apontavam para pendências removidas (`c04`, `c05`, `c11`, `c12`, `c13`) em entidades, casos de uso, requisitos, regras, fontes e histórico.
- Mantido `raw/dominio/minimundo.md` intacto; pendências ativas `P01`, `P02` e `P03` permanecem abertas.
