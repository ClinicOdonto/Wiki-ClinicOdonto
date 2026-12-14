---
title: "P10 — Verificação da pasta tools e dos schemas"
type: registro
status: resolvida
created: 2026-12-13
updated: 2026-12-13
source: [arquivo ClinicOdonto-LLM-Wiki-atualizado.zip, arquivo ClinicaOdontologica.zip]
tags: [verificacao, wiki, tools, schema, lint]
---

# P10 — Verificação da pasta tools e dos schemas

> Registro histórico/documental. Esta página não representa uma pendência ativa nem uma tarefa obrigatória de implementação.

- **Tipo:** Verificação de inventário
- **Situação:** esclarecida; não permanece como pendência técnica confirmada

## Resultado da comparação dos arquivos

Foram encontrados dois contextos diferentes:

1. **Repositório da Wiki:** contém `tools/revisar_wiki.py`, script de lint que verifica frontmatter, tipos, status, links relativos, páginas órfãs, etiquetas de evidência e possíveis dados sensíveis.
2. **ZIP da aplicação:** não contém uma pasta `tools/` no projeto Java.

Não foram encontrados arquivos de schema dentro da pasta `tools/` da Wiki. Entretanto, os arquivos recebidos não estabelecem que schemas formais devam existir nessa pasta nem especificam seu formato.

## Conclusão

Não há evidência suficiente para classificar a ausência de schemas como defeito ou pendência da aplicação. O lint da Wiki existe. Assim, P10 deixa de constar entre as pendências ativas. Se a equipe tiver uma exigência externa de schemas formais, ela deverá ser documentada separadamente com a especificação correspondente.

## Comando de lint

```bash
python tools/revisar_wiki.py
```

## Limite desta revisão

Nenhum arquivo da pasta `tools/` foi criado, removido ou modificado.
