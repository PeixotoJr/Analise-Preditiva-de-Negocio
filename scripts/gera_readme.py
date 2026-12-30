"""Escreve a tabela de encontros do README. Uso na raiz: python scripts/gera_readme.py [--conferir]
Com --conferir, não grava: só avisa se a tabela está desatualizada."""
import json
import re
import sys

from catalogo import RAIZ, encontros


def elo(texto, arquivo):
    return f"[{texto}]({arquivo})" if arquivo else f"{texto} (em desenvolvimento)"


def caderno(x, repo):
    return elo(x["codigo"], x["arquivo"]) + (f" ([Colab](https://colab.research.google.com/github/{repo}/blob/main/{x['arquivo']}))" if repo else "")


def tabela():
    repo = json.loads((RAIZ / "site/config.json").read_text(encoding="utf-8"))["repositorio"]
    o = ["| Encontro | Aulas | Tema | Slides | Laboratórios | Notebooks | Projeto |", "|---:|---|---|---|---|---|---|"]
    for e in encontros():
        a, b = (x["aula"] for x in e["aulas"])
        o.append(f"| {e['encontro']} | {a} e {b} | {e['titulo']} | {elo('PDF', e['pdf'])} | "
                 + (", ".join(elo(x["codigo"], x["arquivo"]) for x in e["laboratorios"]) or "–") + " | "
                 + (", ".join(caderno(x, repo) for x in e["notebooks"]) or "–") + " | "
                 + (", ".join(f"{c} (aula {n})" for c, n in e["projeto"]) or "–") + " |")
    return "\n".join(o)


def texto(antes):
    return re.sub(r"(<!-- encontros:inicio -->\n).*?(<!-- encontros:fim -->)", lambda m: m[1] + tabela() + "\n" + m[2], antes, flags=re.S)


if __name__ == "__main__":
    f = RAIZ / "README.md"
    antes = f.read_text(encoding="utf-8")
    depois = texto(antes)
    if "--conferir" in sys.argv:
        sys.exit("README desatualizado: rode python scripts/gera_readme.py" if antes != depois else 0)
    f.write_text(depois, encoding="utf-8")
    print("README.md atualizado")
