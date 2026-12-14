{{ARQUIVO}} — Esquema do LLM Wiki: ClinicOdonto (Sistema de Gerenciamento para Clinica Odontologica)

<!-- @IF AGENTE=claude -->
Este repositório é a base de conhecimento do projeto acadêmico ClinicOdonto (disciplina Banco de Dados II, 2026.2, IFPB Campus Esperança), no padrão Open Knowledge Format (OKF) e na ideia de LLM Wiki de Karpathy: o agente **mantém** uma wiki em Markdown entre as fontes e as perguntas.
<!-- @ENDIF -->
<!-- @IF AGENTE=gemini -->
As regras completas estão em **CLAUDE.md**. Leia esse arquivo e `wiki/index.md` antes de qualquer tarefa.

## Orientações específicas (Antigravity / Gemini)
- Nunca leia nem copie `.env`, senhas, tokens ou dados reais de pacientes.
- Ao terminar uma ingestão: atualize `wiki/index.md`, `mkdocs.yml` e `wiki/log.md`, e rode `python tools/revisar_wiki.py`.
- Comandos úteis: `ingerir raw/<arquivo>`, `revisar a wiki`, `responder com base na wiki: <pergunta>`.
<!-- @ENDIF -->

<!-- @IF PERFIL=completo -->
## Estrutura
| Pasta | Função | Quem escreve |
|---|---|---|
| `raw/` | evidências originais (PDFs, imagens, SQL, transcrições) | a equipe; **o agente só lê** |
| `wiki/` | conhecimento compilado | o agente, revisado pela equipe |
| `modelos/` | modelos de página (caso de uso, entidade, pendência, regra de negócio, requisito, laboratório, decisão, síntese) | a equipe |
| `tools/` | scripts (revisão da wiki) | a equipe |

Dentro de `wiki/`: `atores/`, `casos-de-uso/`, `requisitos/`, `entidades/`, `regras-de-negocio/`, `politicas/`, `labs/`, `sinteses/`, `decisoes/`, `pendencias/`, `fontes/`, `glossario/`, `assets/`, mais `index.md` e `log.md`.
<!-- @ENDIF -->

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

<!-- @IF PERFIL=completo -->
## Convenções
- **Tipos:** `indice`, `registro`, `laboratorio`, `sintese`, `decisao`, `entidade`, `ator`, `caso-de-uso`, `regra-de-negocio`, `requisito-funcional`, `requisito-nao-funcional`, `pendencia`, `fonte`, `politica`, `glossario`.
- **Status:** `rascunho`, `estavel`, `em-revisao`, `obsoleto`; nas pendências também `resolvida`.
- **Campos:** `title`, `type`, `status`, `created`, `updated`, `source`, `tags` (e `date` nos laboratórios). Os nomes dos campos seguem o OKF e ficam em inglês.
- **Identificadores:** `C01..` contradições, `P01..` perguntas em aberto, `RN01..` regras, `RF01..` requisitos funcionais. O identificador vai no título e no nome do arquivo.
- Links Markdown relativos e nomes de arquivo estáveis, em minúsculas e sem acento.
- Use o modelo de `modelos/` quando houver um para o tipo; para os demais, copie a estrutura de uma página existente do mesmo tipo.

## Etiquetas de evidência
- `[confirmado]`: consta de fonte primária em `raw/`.
- `[relatado]`: vem de relato da equipe, sem fonte primária anexada.
- `[inferido]`: interpretação derivada; deve ficar explícita.
- `[pendente]`: precisa de confirmação.

## Operações
### Ingestão (`ingerir raw/<arquivo>`)
1. Leia `wiki/index.md` e `wiki/log.md`.
2. Leia a fonte inteira. Se for nova, arquive-a em `raw/` sem modificá-la e crie `wiki/fontes/<nome>.md`.
3. Crie ou atualize **todas** as páginas afetadas: entidades, casos de uso, regras, requisitos, políticas, laboratórios, sínteses, decisões, glossário.
4. Registre contradições e dúvidas em `pendencias/` e atualize `pendencias/visao-geral.md`.
5. Atualize `wiki/index.md` e `mkdocs.yml` (navegação) e acrescente uma entrada em `wiki/log.md`.
6. Rode `python tools/revisar_wiki.py`.

### Consulta
1. Comece por `wiki/index.md`; abra só as páginas relevantes e suas fontes.
2. Responda só com o que as páginas sustentam, citando os caminhos.
3. Se a wiki não cobre o assunto, diga isso.
4. Se a resposta gerar conhecimento reutilizável, ofereça gravá-lo como síntese.

### Revisão (lint)
Rode `python tools/revisar_wiki.py` e relate: páginas sem `type`, `title` ou `status` válido, links quebrados, páginas órfãs, etiquetas fora do padrão e possíveis dados sensíveis. Revise também contradições entre fontes, código e wiki, e afirmações sem evidência.

## Formato do registro (`wiki/log.md`)
`## [AAAA-MM-DD] operação | assunto`, seguido de uma lista curta do que foi criado, atualizado e deixado pendente.
<!-- @ENDIF -->

{{AVISO_GERACAO}}
