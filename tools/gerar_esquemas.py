
from pathlib import Path
import re

RAIZ = Path(__file__).resolve().parent.parent
BASE = RAIZ / "tools" / "esquema.base.md"

AVISO = (
    "<!-- Gerado por tools/gerar_esquemas.py a partir de "
    "tools/esquema.base.md. Edite apenas tools/esquema.base.md. -->"
)

AGENTES = {
    "claude": (
        "CLAUDE.md",
        "completo",
        "# ClinicOdonto — instruções da LLM Wiki",
    ),
    "gemini": (
        "GEMINI.md",
        "enxuto",
        "# ClinicOdonto — instruções para o agente (Antigravity / Gemini)",
    ),
}


def gerar(base, agente, perfil, arquivo, titulo):
    linhas = []
    pilha = []

    for numero, linha in enumerate(base.splitlines(), 1):
        marcador = linha.strip()
        condicao = re.fullmatch(
            r"<!-- @IF (AGENTE|PERFIL)=([a-z]+) -->", marcador
        )

        if condicao:
            chave, valor = condicao.groups()
            ativo = valor == {"AGENTE": agente, "PERFIL": perfil}[chave]
            pilha.append(ativo and all(pilha) if pilha else ativo)

        elif marcador == "<!-- @ENDIF -->":
            if not pilha:
                raise ValueError(f"Linha {numero}: @ENDIF sem @IF.")
            pilha.pop()

        elif marcador.startswith("<!-- @"):
            raise ValueError(f"Linha {numero}: diretiva inválida.")

        elif not pilha or all(pilha):
            linhas.append(linha)

    if pilha:
        raise ValueError(f"Existe @IF sem @ENDIF para {agente}.")

    texto = "\n".join(linhas)
    texto = texto.replace("{{TITULO}}", titulo)
    texto = texto.replace("{{AVISO_GERACAO}}", AVISO)

    if "{{" in texto or "}}" in texto:
        raise ValueError(f"Variável não substituída em {arquivo}.")

    return re.sub(r"\n{3,}", "\n\n", texto).strip() + "\n"


def main():
    base = BASE.read_text(encoding="utf-8").replace("\r\n", "\n")

    resultados = []

    for agente, (arquivo, perfil, titulo) in AGENTES.items():
        texto = gerar(base, agente, perfil, arquivo, titulo)
        resultados.append((arquivo, texto))

    for arquivo, texto in resultados:
        (RAIZ / arquivo).write_bytes(texto.encode("utf-8"))
        print(f"Gerado: {arquivo}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as erro:
        print(f"Erro: {erro}")
        raise SystemExit(1)
