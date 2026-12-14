# ClinicOdonto — LLM Wiki

Base de conhecimento do projeto ClinicOdonto (Banco de Dados II, IFPB Campus Esperança), escrita em Markdown no padrão **Open Knowledge Format (OKF)**, mantida com auxílio de agentes de IA e publicada com MkDocs Material.

## Estrutura

```text
ClinicOdonto-LLM-Wiki/
├── CLAUDE.md
├── GEMINI.md
├── README.md
├── mkdocs.yml
├── modelos/                  modelos de página
├── raw/                      evidências originais (não editar)
├── tools/
│   ├── esquema.base.md       modelo das instruções dos agentes
│   ├── gerar_esquemas.py     geração das instruções
│   └── revisar_wiki.py       revisão da documentação (lint)
├── wiki/                     documentação por assunto
└── .github/workflows/        publicação no GitHub Pages
```

## Como usar

**Obsidian:** abra a pasta do repositório como cofre. Comece por `wiki/index.md`.

**Antigravity ou Claude Code:** abra a pasta do repositório. O agente utiliza `GEMINI.md` ou `CLAUDE.md` como referência para seguir as regras da Wiki.

Exemplos de pedidos:
- `ingerir raw/<arquivo>`: lê a fonte e atualiza as páginas afetadas, o índice e o registro.
- `revisar a wiki`: executa a revisão e relata os problemas.
- `responder com base na wiki: <pergunta>`.

## Manutenção

**Gerar as instruções dos agentes:**

Após alterar `tools/esquema.base.md`, execute:

```bash
python tools/gerar_esquemas.py
```

O comando atualiza `CLAUDE.md` e `GEMINI.md`. Não edite esses arquivos diretamente; faça as alterações no arquivo-base.

**Revisar a Wiki (lint):**

```bash
python tools/revisar_wiki.py
```

**Executar o site localmente:**

```bash
pip install mkdocs-material
python -m mkdocs serve
```

Acesse `http://127.0.0.1:8000/`.

## Regras principais

- `raw/` é somente leitura. A documentação é construída a partir dessas fontes.
- Cada afirmação deve apresentar uma etiqueta: `[confirmado]`, `[relatado]`, `[inferido]` ou `[pendente]`.
- Contradições entre fontes devem ser registradas em `wiki/pendencias/`. Nenhuma versão deve ser escolhida sem evidências.
- Nunca registrar senhas, tokens, arquivos `.env` ou dados reais de pacientes.

Esta Wiki não integra API de LLM, embeddings ou banco vetorial: é uma documentação organizada em Markdown.
