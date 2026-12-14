---
title: "Armazenamento de documentos no ClinicOdonto"
type: sintese
status: em-revisao
created: 2026-12-11
updated: 2026-12-13
source: [projeto ClinicaOdontologica.zip, raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [storage, s3, supabase, documentos, seguranca]
---

# Armazenamento de documentos

## Componentes presentes

O projeto possui duas partes relacionadas ao armazenamento:

- Pacote `Storage`: `SupabaseS3Config`, `SupabaseS3Service`, `ArmazenamentoService` e `SupabaseS3Controller`.
- Pacote `Documento`: `Documento`, `ServiceDocumento`, `RepositoryDocumento` e `ControllerDocumento`.

`SupabaseS3Service` implementa `ArmazenamentoService` e usa AWS SDK S3 para enviar e excluir objetos no bucket configurado. `SupabaseS3Config` lê endpoint, região, access key e secret key das propriedades `supabase.s3.*`. O bucket definido em `application.properties` é `clinicodonto-documentos`.

## Upload associado a paciente e prontuário

`POST /api/documentos/upload` é mapeado por `ControllerDocumento`. Recebe:
- `idPaciente` e `idProntuario` (UUID);
- `tipoDocumento` (obrigatório);
- `arquivo` (obrigatório);
- `dente` e `descricao` (opcionais).

`ServiceDocumento` verifica se paciente e prontuário existem e se o prontuário pertence ao paciente informado. Também valida arquivo não vazio, tamanho máximo de 10 MB e MIME type PDF, JPEG ou PNG. Depois envia o arquivo ao Storage e persiste os metadados na tabela `documentos`. Se a persistência falha, tenta excluir o objeto enviado.

A entidade `Documento` contém `id`, `idPaciente`, `idProntuario`, `dente`, `tipoDocumento`, `descricao`, `nomeArquivo`, `chaveStorage` e `dataUpload`. Os vínculos são representados por campos UUID simples, não por associações JPA explícitas.

## Upload direto de objeto

`SupabaseS3Controller` também está mapeado em `/api/documentos/upload` e possui `@PostMapping("/upload")`; a rota composta é `POST /api/documentos/upload/upload`. Esse endpoint recebe apenas `arquivo`, envia o objeto ao Storage e devolve a chave. Ele não cria registro na entidade `Documento`.

Assim, os dois endpoints têm finalidades diferentes: o primeiro associa o arquivo a paciente/prontuário e persiste metadados; o segundo realiza upload direto do objeto.

## Limitações identificadas no código

- Não foi encontrado endpoint de download ou consulta de documentos nos controladores analisados.
- Não foi encontrado endpoint de exclusão de documento/metadado, embora `SupabaseS3Service` tenha método interno para excluir objeto.
- O fluxo de upload associado persiste metadados; o fluxo direto de Storage apenas envia o objeto e devolve a chave.
- Não foi identificada autorização específica por papel ou por vínculo do usuário com o paciente dentro de `ServiceDocumento`; a proteção visível no backend é a exigência global de JWT.
- A privacidade e as políticas do bucket não podem ser confirmadas apenas pelo código.
- A região e o endpoint efetivos dependem das variáveis de ambiente; seus valores não estão definidos no ZIP.

## Segurança

As credenciais S3 são obtidas por variáveis de ambiente. Não inserir chaves, tokens, URLs assinadas ou dados de pacientes nesta Wiki.

## Fontes

- Projeto: `src/main/java/.../Storage/` e `src/main/java/.../Documento/`.
- [Lab 05 — Object Storage](../labs/2026-10-21-object-storage.md).
- [Pendências](../pendencias/visao-geral.md).
