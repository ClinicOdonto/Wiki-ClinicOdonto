#!/usr/bin/env python3
"""Revisão da wiki (LINT): frontmatter, tipos, status, links, páginas órfãs,
etiquetas de evidência e possíveis dados sensíveis.

Uso:  python tools/revisar_wiki.py
Requer PyYAML (já instalado junto com o mkdocs-material).
Sai com código 1 se encontrar erros.
"""
import os, re, sys
import yaml

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKI = os.path.join(RAIZ, "wiki")
TIPOS = {"indice", "registro", "laboratorio", "sintese", "decisao", "entidade", "ator", "caso-de-uso",
         "regra-de-negocio", "requisito-funcional", "requisito-nao-funcional", "pendencia", "fonte",
         "politica", "glossario"}
STATUS = {"rascunho", "estavel", "em-revisao", "obsoleto", "resolvida"}
ETIQUETAS_INGLES = ["[confirmed]", "[reported]", "[inferred]", "[pending]"]
SENSIVEL = [
    (re.compile(r"(?i)\b(password|senha|token|api[_-]?key|secret)\s*[:=]\s*\S{6,}"), "possível credencial"),
    (re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b"), "possível CPF"),
    (re.compile(r"eyJ[A-Za-z0-9_-]{20,}"), "possível token JWT"),
]

def paginas():
    for d, _, fs in os.walk(WIKI):
        for f in fs:
            if f.endswith(".md"):
                yield os.path.join(d, f)

def main():
    erros, avisos, ligados, todas = [], [], set(), set()
    for p in paginas():
        rel = os.path.relpath(p, RAIZ)
        todas.add(os.path.normpath(p))
        t = open(p, encoding="utf-8").read()
        m = re.match(r"---\n(.*?)\n---\n", t, re.S)
        if not m:
            erros.append(f"{rel}: sem frontmatter"); continue
        try:
            y = yaml.safe_load(m.group(1)) or {}
        except Exception as e:
            erros.append(f"{rel}: YAML inválido ({e})"); continue
        for campo in ("title", "type", "status"):
            if not y.get(campo):
                erros.append(f"{rel}: falta `{campo}`")
        if y.get("type") and y["type"] not in TIPOS:
            erros.append(f"{rel}: type `{y['type']}` fora da lista")
        if y.get("status") and y["status"] not in STATUS:
            erros.append(f"{rel}: status `{y['status']}` fora da lista")
        for e in ETIQUETAS_INGLES:
            if e in t:
                erros.append(f"{rel}: etiqueta em inglês {e}")
        for rx, msg in SENSIVEL:
            if rx.search(t):
                avisos.append(f"{rel}: {msg}")
        for alvo in re.findall(r"\]\(([^)\s]+)\)", t):
            if re.match(r"^(https?:|mailto:|#)", alvo):
                continue
            caminho = os.path.normpath(os.path.join(os.path.dirname(p), alvo.split("#")[0]))
            if not os.path.exists(caminho):
                erros.append(f"{rel}: link quebrado -> {alvo}")
            elif caminho.endswith(".md"):
                ligados.add(caminho)
    for p in sorted(todas - ligados):
        if os.path.basename(p) not in ("index.md",):
            avisos.append(f"{os.path.relpath(p, RAIZ)}: página órfã (ninguém aponta para ela)")
    print(f"{len(todas)} páginas verificadas")
    for a in avisos: print("AVISO:", a)
    for e in erros: print("ERRO: ", e)
    print(f"{len(erros)} erro(s), {len(avisos)} aviso(s)")
    sys.exit(1 if erros else 0)

if __name__ == "__main__":
    main()
