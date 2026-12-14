# ClinicOdonto — LLM Wiki

Base de conhecimento do projeto ClinicOdonto, no padrão **Open Knowledge Format (OKF)**.

```text
raw/        fontes originais do projeto (não editar)
wiki/       documentação organizada por assunto
modelos/    modelos de páginas
tools/      esquema.base.md, gerar_esquemas.py, revisar_wiki.py
CLAUDE.md   instruções para Claude Code (gerado)
GEMINI.md   instruções para Gemini/Antigravity (gerado)
```

## Uso

1. Abra a pasta do repositório no **Obsidian** e comece por `wiki/index.md`.
2. Abra o projeto no **Claude Code** ou **Antigravity** para trabalhar com a Wiki.
3. Peça: `ingerir raw/<arquivo>` para incorporar uma fonte à documentação.
4. Peça: `revisar a wiki` para verificar problemas na documentação.
5. Faça perguntas usando: `responder com base na wiki: <pergunta>`.

## Manutenção

- Gerar as instruções dos agentes: `python tools/gerar_esquemas.py`
- Revisar a documentação: `python tools/revisar_wiki.py`
- Executar o site localmente: `python -m mkdocs serve`

## Regras principais

- `raw/` contém fontes originais e não deve ser alterada.
- As afirmações devem utilizar etiquetas de evidência: `[confirmado]`, `[relatado]`, `[inferido]` ou `[pendente]`.
- Contradições devem ser registradas em `wiki/pendencias/`.
- Nunca registrar credenciais ou dados reais de pacientes.

A Wiki é uma documentação em Markdown, sem integração com API de LLM, embeddings ou banco vetorial.
