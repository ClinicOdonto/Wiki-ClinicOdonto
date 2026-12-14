# ClinicOdonto — LLM Wiki

Base de conhecimento do projeto ClinicOdonto (Banco de Dados II, IFPB Campus Esperança), em Markdown no padrão **Open Knowledge Format (OKF)**, mantida por um agente de IA e publicada com MkDocs Material.

## Estrutura

```text
ClinicOdonto-LLM-Wiki/
├── CLAUDE.md
├── GEMINI.md
├── README.md
├── mkdocs.yml
├── modelos/              modelos de página
├── raw/                  evidências originais (não editar)
├── tools/
│   └── revisar_wiki.py   lint da Wiki
├── wiki/                 documentação organizada por assunto
└── .github/workflows/    publicação no GitHub Pages
```

## Como usar

**Obsidian:** abra a pasta do repositório como cofre. Comece por `wiki/index.md`.

**Antigravity ou Claude Code:** abra a pasta do repositório. O agente lê `GEMINI.md` ou `CLAUDE.md` e segue as regras. Exemplos de pedido:
- `ingerir raw/<arquivo>`: lê a fonte e atualiza as páginas afetadas, o índice e o registro.
- `revisar a wiki`: roda a revisão e relata os problemas.
- `responder com base na wiki: <pergunta>`.

**Revisão (lint):**

```bash
python tools/revisar_wiki.py
```

**Site local (MkDocs):**

```bash
pip install mkdocs-material
python -m mkdocs serve
```

Acesse `http://127.0.0.1:8000/`.

## Regras principais

- `raw/` é só leitura. A Wiki é escrita a partir dele.
- Cada afirmação traz uma etiqueta: `[confirmado]`, `[relatado]`, `[inferido]` ou `[pendente]`.
- Contradições entre fontes viram uma página em `wiki/pendencias/`; nenhuma versão é escolhida sem evidência.
- Nunca registrar senhas, tokens, `.env` nem dados reais de pacientes.

Esta Wiki não integra API de LLM, embeddings nem banco vetorial: é documentação.

## Estado da implementação (comparação de 13/12/2026)

A documentação foi comparada com o ZIP da aplicação e com o relatório de Banco de Dados II. A análise estática do backend, endpoints, armazenamento, segurança, cache e persistência está em `wiki/sinteses/arquitetura-backend.md`.

As pendências técnicas confirmadas no material enviado são: estratégia de schema/Flyway ainda não esclarecida (P07), ativação/configuração do Redis em conflito com Caffeine (P08) e método `getVersion()` incompleto na entidade Recepcionista (P09). A antiga P10 foi encerrada como verificação: `tools/` da Wiki contém o lint; o ZIP da aplicação não tem essa pasta, e não foi apresentada exigência de schemas formais.

A inspeção foi estática. Build, testes e conexões com serviços externos não foram executados. Nenhum código, configuração, banco ou arquivo da pasta `tools/` foi alterado.
