---
title: "Laboratório 5 — Object Storage"
type: laboratorio
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
date: 2026-10-21
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [laboratorio, object-storage, supabase, s3, documentos]
---

# Laboratório 5 — Object Storage

**Data:** 21/10/2026

**Neste laboratório:**
- [Armazenamento de documentos](../sinteses/armazenamento-de-documentos.md)
- [Decisão: migração Neon → Supabase](../decisoes/migracao-neon-supabase.md)
- [Políticas da tabela `documentos`](../politicas/documentos.md)

## Tema e objetivos
**Object Storage com Supabase Storage e S3.** Estudar e iniciar a implementação no sistema, incluindo a migração do banco do Neon para o Supabase e a estrutura para relacionar documentos a pacientes e prontuários. **[confirmado]**

## Fundamentação teórica
Ver [Armazenamento de documentos](../sinteses/armazenamento-de-documentos.md).

## Atividades realizadas
| Atividade | Responsável |
|---|---|
| Aula sobre Object Storage (21/10/2026) | equipe |
| Migração do banco do Neon para o Supabase | Kamilly e Júlia |
| Início da configuração S3: `SupabaseS3Config`, `SupabaseS3ConnectionTest`, `SupabaseS3Service` | Kamilly e Júlia |
| Aprimoramento das classes de configuração e conexão | Júlia |
| Criação do bucket `clinicodonto-documentos` | Júlia |
| Endpoints de teste da conexão com o banco | Júlia |
| Propriedades do projeto e variáveis de ambiente (credenciais S3 e bucket) | Júlia |
| Tratamento de erros nas classes de conexão | Júlia |
| `SupabaseS3UploadTest` (teste de envio de arquivos) | Júlia |
| Pasta `Documento`: `ServiceDocumento`, `ControllerDocumento`, `RepositoryDocumento` | Júlia |
| Testes no Postman | Júlia e Kamilly |

## Implementação (SQL/código/comandos)
Código em `ClinicOdonto/ClinicaOdontologica` (branch `dev`), pasta `.../Documento` (link no relatório). Credenciais ficam em variáveis de ambiente e **nunca** na Wiki. **[confirmado]** que o link existe; conteúdo **[pendente]** de inspeção.

## Evidências e resultados
Conexão com o Supabase Storage estabelecida, bucket criado e estrutura inicial de gerenciamento de documentos desenvolvida. Os testes "contribuíram para iniciar a validação" do envio e da associação de documentos a pacientes e prontuários, ou seja, a validação **não** é descrita como concluída. **[confirmado]**

## Dificuldades e soluções
Não registradas.

## Relação com laboratórios anteriores
Troca a hospedagem do banco (Neon → Supabase) usada desde o [Lab 04](2026-09-23-backend.md).

## Decisões e justificativas
[Migração Neon → Supabase](../decisoes/migracao-neon-supabase.md); motivo **[pendente]**.

## Comparação com o código atual
O código confirma o limite de 10 MB, os tipos PDF/JPEG/PNG, `SupabaseS3Controller` e o bucket `clinicodonto-documentos`. Os valores efetivos de região e endpoint são fornecidos por variáveis de ambiente e não podem ser confirmados pelo ZIP. Ver [C10](../historico/questoes-documentais/c10-configuracao-do-storage-relatada.md).

## Pendências e dúvidas
O relatório repete o mesmo link do GitHub duas vezes; o segundo provavelmente deveria apontar para outra parte. **[pendente]**

## Fontes
- [Relatório de laboratório — Lab 05, p. 7–8](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf)
