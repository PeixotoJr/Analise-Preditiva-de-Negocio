"""Em uma pasta limpa, refaz_tudo.py recria as bases, os dados dos slides, os laboratórios, os notebooks e as listas?"""
import pathlib
import shutil
import subprocess
import sys

import pytest
from comparacao import diferencas

FONTES = ["scripts", "fontes_notebooks", "fontes_listas", "comum"]
# Podem variar um pouco entre versões e sistemas: Prophet, otimizadores e sorteios de árvores
MARGEM = .05


@pytest.mark.lento
def test_refaz_tudo(tmp_path):
    raiz = pathlib.Path.cwd()
    for p in FONTES:
        shutil.copytree(raiz / p, tmp_path / p, ignore=shutil.ignore_patterns("__pycache__"))
    (tmp_path / "site").mkdir()
    shutil.copy(raiz / "site/config.json", tmp_path / "site")          # o repositório informado muda os notebooks
    (tmp_path / "fontes_lab").mkdir()
    for f in (raiz / "fontes_lab").glob("*.html"):
        shutil.copy(f, tmp_path / "fontes_lab")
    r = subprocess.run([sys.executable, "-B", "scripts/refaz_tudo.py"], cwd=tmp_path, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout[-2000:]
    gerados = [p for d in ("datasets", "fontes_lab", "unidades", "listas") for p in (tmp_path / d).rglob("*") if p.is_file()]
    assert len(gerados) > 300
    falhas = []
    for g in gerados:
        rel = g.relative_to(tmp_path)
        orig = raiz / rel
        if not orig.exists():
            falhas.append(f"{rel}: não está no repositório")
        elif g.suffix != ".pdf" and g.read_bytes() != orig.read_bytes():      # o PDF do gráfico depende da versão do matplotlib
            falhas += [f"{rel}: {d}" for d in diferencas(orig.read_text(encoding="utf-8"), g.read_text(encoding="utf-8"), MARGEM)[:3]]
    feitos = {g.relative_to(tmp_path).as_posix() for g in gerados}
    prontos = [p for q in ("datasets/*.csv", "fontes_lab/dados/*.json", "unidades/*/laboratorios/*.html", "unidades/*/notebooks/*.ipynb", "listas/*.md") for p in raiz.glob(q)]
    falhas += [f"{p.relative_to(raiz)}: ninguém gera este arquivo" for p in prontos if p.relative_to(raiz).as_posix() not in feitos]
    assert not falhas, "\n".join(falhas[:30])
