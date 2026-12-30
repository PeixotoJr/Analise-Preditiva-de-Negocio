"""Executa um notebook a partir de fontes_notebooks/, com trocas nas linhas "Altere aqui", e guarda o que cada célula mostrou."""
import ast
import contextlib
import io
import os
import pathlib
import re
import shutil
import sys
import tempfile
import warnings

RAIZ = pathlib.Path(__file__).resolve().parents[2]


def celulas(cod):
    f = next((RAIZ / "fontes_notebooks").glob(f"*__{cod}_*.py"))
    p = re.split(r"^# %%(.*)\n", f.read_text(encoding="utf-8"), flags=re.M)[1:]
    return [("texto" if "markdown" in t else "codigo", c) for t, c in zip(p[::2], p[1::2])]


def respostas(cod):
    """Texto do bloco recolhido de respostas, em uma linha só."""
    t = "\n".join(re.sub(r"^# ?", "", c, flags=re.M) for tipo, c in celulas(cod) if tipo == "texto")
    return " ".join(" ".join(re.findall(r"<details>.*?</details>", t, flags=re.S)).split())


def executa(cod, trocas=()):
    """trocas: pares (texto da fonte, texto novo). Devolve (tudo que foi impresso, variáveis no fim)."""
    import matplotlib
    matplotlib.use("Agg", force=True)
    import matplotlib.pyplot as plt
    import pandas as pd
    fontes = [c for t, c in celulas(cod) if t == "codigo"]
    for velho, novo in trocas:
        assert sum(c.count(velho) for c in fontes) == 1, f"{cod}: a linha {velho!r} mudou ou não é única"
        fontes = [c.replace(velho, novo) for c in fontes]
    amb, tela, antes = {"__name__": "__main__", "display": lambda *a: print(*a)}, io.StringIO(), os.getcwd()
    with tempfile.TemporaryDirectory() as tmp, warnings.catch_warnings(), contextlib.redirect_stdout(tela), \
            pd.option_context("display.width", 300, "display.max_columns", 40, "display.max_rows", 200):
        shutil.copytree(RAIZ / "datasets", tmp, dirs_exist_ok=True)
        os.chdir(tmp)
        try:
            warnings.simplefilter("ignore")
            for c in fontes:
                arv = ast.parse(re.sub(r"^\s*[!%].*$", "", c, flags=re.M))
                fim = arv.body.pop() if arv.body and isinstance(arv.body[-1], ast.Expr) else None
                exec(compile(arv, cod, "exec"), amb)
                if fim is not None:                              # como no Colab, mostra o valor da última linha
                    v = eval(compile(ast.Expression(fim.value), cod, "eval"), amb)
                    if v is not None:
                        print(v.data if hasattr(v, "to_latex") and hasattr(v, "data") else v)
        finally:
            os.chdir(antes)
            plt.close("all")
    return tela.getvalue(), amb


if __name__ == "__main__":                                       # python tests/notebooks/executor.py N05 "velho=>novo" ...
    print(executa(sys.argv[1], [tuple(a.split("=>")) for a in sys.argv[2:]])[0])
