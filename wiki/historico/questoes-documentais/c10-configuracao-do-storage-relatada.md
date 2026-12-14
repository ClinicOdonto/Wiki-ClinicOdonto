---
title: "C10 — Configuração do storage relatada"
type: registro
status: resolvida
created: 2026-12-11
updated: 2026-12-13
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf, projeto ClinicaOdontologica.zip]
tags: [pendencia, c10, storage]
---

# C10 — Configuração do storage relatada

> Registro histórico/documental. Esta página não representa uma pendência ativa nem uma tarefa obrigatória de implementação.

- **Tipo:** Divergência entre relatório e código
- **Situação:** resolvida para os detalhes que podem ser verificados no ZIP

## O que o relatório registra

O Lab 05 registra o bucket `clinicodonto-documentos`, as classes de integração S3 e o pacote `Documento`, mas não detalha limite de tamanho, tipos MIME nem o controlador de upload direto.

## O que o código atual confirma

- `application.properties` define o bucket `clinicodonto-documentos`.
- `SupabaseS3Config` lê endpoint, região, access key e secret key por propriedades; endpoint e região vêm de variáveis de ambiente.
- `ServiceDocumento` limita arquivos a 10 MB e aceita `application/pdf`, `image/jpeg` e `image/png`.
- `SupabaseS3Controller` existe e disponibiliza upload direto para Storage.
- `ControllerDocumento` implementa upload associado a paciente e prontuário.

## Limite da confirmação

O valor efetivo da região e do endpoint não pode ser confirmado pelo código-fonte, pois depende das variáveis de ambiente do ambiente de execução. Não foram consultadas as configurações do painel Supabase.

## Conclusão

Limite, tipos aceitos e existência dos controladores não são mais apenas relatos: estão presentes no código enviado. A região efetiva continua dependente do ambiente, mas isso não mantém aberta a divergência documental original.

## Fontes

[Relatório dos laboratórios](../../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf) e classes dos pacotes `Storage` e `Documento`.
