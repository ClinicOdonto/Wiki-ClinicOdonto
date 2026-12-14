GEMINI.md — Esquema do LLM Wiki: ClinicOdonto (Sistema de Gerenciamento para Clinica Odontologica)

As regras completas estão em **CLAUDE.md**. Leia esse arquivo e `wiki/index.md` antes de qualquer tarefa.

## Orientações específicas (Antigravity / Gemini)
- Nunca leia nem copie `.env`, senhas, tokens ou dados reais de pacientes.
- Ao terminar uma ingestão: atualize `wiki/index.md`, `mkdocs.yml` e `wiki/log.md`, e rode `python tools/revisar_wiki.py`.
- Comandos úteis: `ingerir raw/<arquivo>`, `revisar a wiki`, `responder com base na wiki: <pergunta>`.

## Princípios
1. Nunca altere, apague ou renomeie nada em `raw/`.
2. Toda página tem frontmatter YAML válido com `type` não vazio (requisito mínimo do OKF).
3. Diferencie sempre `[confirmado]`, `[relatado]`, `[inferido]` e `[pendente]`.
4. Não invente conteúdo de laboratório, resultados, comandos, responsáveis ou decisões.
5. Cite a origem com links relativos para `raw/` ou para páginas da wiki (arquivo, página ou caminho do código).
6. Nunca registre senhas, tokens, chaves, URLs de painéis com identificador de projeto, `.env` nem dados reais de pacientes. Use só dados fictícios.
7. **Preserve contradições:** não escolha uma versão em silêncio. Crie ou atualize uma página em `pendencias/` com as duas versões e as fontes, e marque as páginas afetadas como `em-revisao`.
8. Os arquivos de `labs/` só mudam quando houver fonte nova sobre o laboratório.
9. Escreva em português.

<!-- Gerado por tools/gerar_esquemas.py a partir de tools/esquema.base.md. Edite apenas tools/esquema.base.md. -->
