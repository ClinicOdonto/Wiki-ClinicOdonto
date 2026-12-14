#!/usr/bin/env python3
"""Gerador de arquivos de instruções de agentes (CLAUDE.md e GEMINI.md)
a partir da fonte única `tools/esquema.base.md`.

Uso:
  python tools/gerar_esquemas.py
  python tools/gerar_esquemas.py --dry-run
  python tools/gerar_esquemas.py --check
  python tools/gerar_esquemas.py --agente gemini
"""

import argparse
import difflib
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAMINHO_BASE = os.path.join(RAIZ, "tools", "esquema.base.md")
AVISO_GERACAO = (
    "<!-- Gerado por tools/gerar_esquemas.py a partir de tools/esquema.base.md. "
    "Edite apenas tools/esquema.base.md. -->"
)

PERFIS = {
    "claude": {
        "arquivo": "CLAUDE.md",
        "variaveis": {
            "TITULO": "# ClinicOdonto — instruções da LLM Wiki",
            "AVISO_GERACAO": AVISO_GERACAO,
        },
        "condicoes": {
            "AGENTE": "claude",
            "PERFIL": "completo",
        },
    },
    "gemini": {
        "arquivo": "GEMINI.md",
        "variaveis": {
            "TITULO": "# ClinicOdonto — instruções para o agente (Antigravity / Gemini)",
            "AVISO_GERACAO": AVISO_GERACAO,
        },
        "condicoes": {
            "AGENTE": "gemini",
            "PERFIL": "enxuto",
        },
    },
}

ALVOS_AUTORIZADOS = {
    os.path.normpath(os.path.join(RAIZ, cfg["arquivo"]))
    for cfg in PERFIS.values()
}

VALORES_VALIDOS = {
    "AGENTE": {"claude", "gemini"},
    "PERFIL": {"completo", "enxuto"},
}

RX_DIRETIVA_AT = re.compile(r"^<!--\s*@")
RX_IF = re.compile(r"^<!--\s*@IF\s+([A-Z_]+)=([a-z0-9_-]+)\s*-->$")
RX_ENDIF = re.compile(r"^<!--\s*@ENDIF\s*-->$")
RX_PLACEHOLDER = re.compile(r"\{\{([A-Z0-9_]+)\}\}")

ANCHORS_COMUNS = (
    "## Princípios",
    "[confirmado]",
    "[relatado]",
    "[inferido]",
    "[pendente]",
    "raw/",
    "`type`",
    "pendencias/",
    "labs/",
    ".env",
    "python tools/revisar_wiki.py",
)

ANCHORS_POR_AGENTE = {
    "claude": (
        "# ClinicOdonto — instruções da LLM Wiki",
        "## Estrutura",
        "## Convenções",
        "## Etiquetas de evidência",
        "## Operações",
        "### Ingestão",
        "### Consulta",
        "### Revisão (lint)",
        "## Formato do registro",
        "C01..",
        "P01..",
        "RN01..",
        "RF01..",
        "em-revisao",
        "wiki/log.md",
        "mkdocs.yml",
    ),
    "gemini": (
        "# ClinicOdonto — instruções para o agente (Antigravity / Gemini)",
        "As regras completas estão em **CLAUDE.md**.",
        "wiki/index.md",
        "Nunca leia nem copie",
        "Comandos úteis:",
        "ingerir raw/<arquivo>",
        "revisar a wiki",
        "responder com base na wiki: <pergunta>",
        "mkdocs.yml",
        "wiki/log.md",
    ),
}


class ErroEsquema(Exception):
    """Erro de sintaxe, marcador, placeholder ou integridade na geração."""


def configurar_saida_utf8():
    """Evita falha de codificação em terminais Windows."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


def ler_base():
    if not os.path.isfile(CAMINHO_BASE):
        raise ErroEsquema(f"Arquivo-base não encontrado: {CAMINHO_BASE}")
    with open(CAMINHO_BASE, "r", encoding="utf-8", newline="") as fh:
        conteudo = fh.read()
    return conteudo.replace("\r\n", "\n").replace("\r", "\n")


def aplicar_condicionais(conteudo, condicoes):
    """Avalia blocos <!-- @IF CHAVE=valor --> ... <!-- @ENDIF -->."""
    linhas_saida = []
    pilha = []

    for num_linha, linha in enumerate(conteudo.splitlines(), start=1):
        limpa = linha.strip()
        if RX_DIRETIVA_AT.match(limpa):
            m_if = RX_IF.match(limpa)
            if m_if:
                chave, valor = m_if.groups()
                if chave not in VALORES_VALIDOS:
                    raise ErroEsquema(
                        f"Linha {num_linha}: chave condicional desconhecida `{chave}`."
                    )
                if valor not in VALORES_VALIDOS[chave]:
                    raise ErroEsquema(
                        f"Linha {num_linha}: valor inválido `{valor}` para `{chave}`."
                    )
                ativo_pai = all(pilha) if pilha else True
                pilha.append(ativo_pai and (condicoes.get(chave) == valor))
                continue

            if RX_ENDIF.match(limpa):
                if not pilha:
                    raise ErroEsquema(
                        f"Linha {num_linha}: `@ENDIF` sem `@IF` correspondente."
                    )
                pilha.pop()
                continue

            raise ErroEsquema(
                f"Linha {num_linha}: diretiva malformada `{limpa}`."
            )

        if all(pilha) if pilha else True:
            linhas_saida.append(linha)

    if pilha:
        raise ErroEsquema(
            f"Bloco `@IF` não fechado até o fim de {os.path.relpath(CAMINHO_BASE, RAIZ)}."
        )

    return "\n".join(linhas_saida)


def substituir_variaveis(texto, variaveis):
    """Substitui placeholders {{CHAVE}} e rejeita desconhecidos ou sobras."""

    def _trocar(match):
        chave = match.group(1)
        if chave not in variaveis:
            raise ErroEsquema(f"Placeholder desconhecido: `{{{{{chave}}}}}`.")
        return variaveis[chave]

    resultado = RX_PLACEHOLDER.sub(_trocar, texto)
    if "{{" in resultado or "}}" in resultado:
        raise ErroEsquema("Restaram marcadores `{{` ou `}}` não resolvidos após substituição.")
    return resultado


def normalizar_texto(texto):
    """Compacta múltiplas linhas em branco e garante LF final único."""
    texto = re.sub(r"\n{3,}", "\n\n", texto)
    return texto.strip() + "\n"


def validar_integridade(nome_agente, texto):
    """Valida invariantes estruturais e normativas antes de qualquer gravação."""
    if "\r" in texto:
        raise ErroEsquema(f"[{nome_agente}] Quebra de linha CR detectada no resultado.")
    if "@IF" in texto or "@ENDIF" in texto:
        raise ErroEsquema(f"[{nome_agente}] Diretiva condicional residual no texto renderizado.")

    ausentes = [
        ancora
        for ancora in (*ANCHORS_COMUNS, *ANCHORS_POR_AGENTE[nome_agente])
        if ancora not in texto
    ]
    if ausentes:
        lista = ", ".join(ausentes)
        raise ErroEsquema(
            f"[{nome_agente}] Falha na validação de integridade; conteúdo ausente: {lista}"
        )


def renderizar_todos(conteudo_base, agentes):
    """Renderiza e valida todos os agentes selecionados em memória."""
    resultados = {}
    for nome_agente in agentes:
        cfg = PERFIS[nome_agente]
        caminho = os.path.normpath(os.path.join(RAIZ, cfg["arquivo"]))
        if caminho not in ALVOS_AUTORIZADOS:
            raise ErroEsquema(f"Destino não autorizado: {caminho}")

        texto = aplicar_condicionais(conteudo_base, cfg["condicoes"])
        texto = substituir_variaveis(texto, cfg["variaveis"])
        texto = normalizar_texto(texto)
        validar_integridade(nome_agente, texto)
        resultados[nome_agente] = (caminho, texto)
    return resultados


def ler_destino_atual(caminho):
    if not os.path.exists(caminho):
        return None
    with open(caminho, "r", encoding="utf-8", newline="") as fh:
        return fh.read()


def imprimir_diff_completo(rel_path, atual, esperado):
    atual_lf = "" if atual is None else atual.replace("\r\n", "\n").replace("\r", "\n")
    if atual is not None and "\r" in atual:
        print(f"  [nota] {rel_path} possui quebras de linha CRLF que serão convertidas para LF.")

    linhas_diff = list(
        difflib.unified_diff(
            atual_lf.splitlines(),
            esperado.splitlines(),
            fromfile=f"a/{rel_path}" if atual is not None else "/dev/null",
            tofile=f"b/{rel_path}",
            lineterm="",
        )
    )
    if linhas_diff:
        for linha in linhas_diff:
            print(linha)
    elif atual != esperado:
        print(f"  Alteração apenas de fim de linha em {rel_path} (CRLF -> LF).")


def executar_check(renderizados):
    desatualizados = 0
    for nome_agente, (caminho, esperado) in renderizados.items():
        rel_path = os.path.relpath(caminho, RAIZ)
        atual = ler_destino_atual(caminho)
        if atual is None:
            print(f"[DESATUALIZADO] {rel_path} ({nome_agente}): arquivo ausente.")
            desatualizados += 1
        elif atual != esperado:
            motivo = "fim de linha CRLF" if atual.replace("\r\n", "\n") == esperado else "conteúdo diferente"
            print(f"[DESATUALIZADO] {rel_path} ({nome_agente}): {motivo}.")
            desatualizados += 1
        else:
            print(f"[ATUALIZADO]    {rel_path} ({nome_agente})")

    print(
        f"Verificação concluída: {len(renderizados) - desatualizados} atualizado(s), "
        f"{desatualizados} desatualizado(s)."
    )
    return 1 if desatualizados else 0


def executar_dry_run(renderizados):
    alteracoes = 0
    for nome_agente, (caminho, esperado) in renderizados.items():
        rel_path = os.path.relpath(caminho, RAIZ)
        atual = ler_destino_atual(caminho)
        if atual is None:
            print(f"[SIMULAÇÃO - SERIA CRIADO]     {rel_path} ({nome_agente})")
            imprimir_diff_completo(rel_path, atual, esperado)
            alteracoes += 1
        elif atual != esperado:
            print(f"[SIMULAÇÃO - SERIA ATUALIZADO] {rel_path} ({nome_agente})")
            imprimir_diff_completo(rel_path, atual, esperado)
            alteracoes += 1
        else:
            print(f"[SIMULAÇÃO - INALTERADO]       {rel_path} ({nome_agente})")

    print(f"Simulação concluída: {alteracoes} arquivo(s) com alterações previstas (nenhum arquivo foi modificado).")
    return 0


def executar_geracao(renderizados):
    criados = 0
    atualizados = 0
    inalterados = 0

    for nome_agente, (caminho, esperado) in renderizados.items():
        rel_path = os.path.relpath(caminho, RAIZ)
        atual = ler_destino_atual(caminho)
        if atual == esperado:
            print(f"[INALTERADO] {rel_path} ({nome_agente})")
            inalterados += 1
            continue

        estado = "CRIADO" if atual is None else "ATUALIZADO"
        with open(caminho, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(esperado)
        print(f"[{estado}] {rel_path} ({nome_agente})")
        if estado == "CRIADO":
            criados += 1
        else:
            atualizados += 1

    print(
        f"Geração concluída: {criados} criado(s), {atualizados} atualizado(s), "
        f"{inalterados} inalterado(s)."
    )
    return 0


def main():
    configurar_saida_utf8()

    parser = argparse.ArgumentParser(
        description="Gera CLAUDE.md e GEMINI.md a partir de tools/esquema.base.md."
    )
    modo = parser.add_mutually_exclusive_group()
    modo.add_argument(
        "--dry-run",
        action="store_true",
        help="Simula a geração exibindo o diff completo sem modificar arquivos.",
    )
    modo.add_argument(
        "--check",
        action="store_true",
        help="Verifica em modo somente leitura se os arquivos estão atualizados.",
    )
    parser.add_argument(
        "--agente",
        choices=("claude", "gemini"),
        help="Executa apenas para o agente especificado.",
    )
    args = parser.parse_args()

    agentes = [args.agente] if args.agente else ["claude", "gemini"]

    try:
        conteudo_base = ler_base()
        renderizados = renderizar_todos(conteudo_base, agentes)
    except ErroEsquema as exc:
        print(f"ERRO: {exc}", file=sys.stderr)
        sys.exit(1)

    if args.check:
        sys.exit(executar_check(renderizados))
    if args.dry_run:
        sys.exit(executar_dry_run(renderizados))
    sys.exit(executar_geracao(renderizados))


if __name__ == "__main__":
    main()
