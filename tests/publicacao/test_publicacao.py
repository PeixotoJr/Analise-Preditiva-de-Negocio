"""Nada que não possa ser público; nenhum link quebrado; documentos gerados em dia."""
import json
import re
import subprocess
import urllib.parse

import pytest
from catalogo import RAIZ, encontros
from classifica_arquivos import classifica

IGNORAR = {"build", ".git", "_site"}


def test_nada_proibido():
    ruins = {c: m for c, (s, m) in classifica(RAIZ).items() if s == "proibido"}
    assert not ruins


@pytest.mark.parametrize("nome,conteudo", [
    ("turmas/2027.csv", "x"), ("notas/av3.md", "x"), ("docs/a.md", "contato: fulano@" + "example.com"), ("docs/b.md", "CPF 123.456." + "789-09"), ("docs/c.md", "(85) 99999" + "-1234"),
    ("artigo.pdf", "x"), (".env", "x"), ("datasets/modelo_clube.joblib", "x"), ("planejamento/planos_de_aula.md", "x"), ("docs/d.md", "ghp_" + "a" * 36), ("unidades/u/slides/aula18_kmeans.tex", "x"), ("docs/e.md", "/home/" + "fulano/arquivo")])
def test_o_filtro_pega(tmp_path, nome, conteudo):
    f = tmp_path / nome
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(conteudo, encoding="utf-8")
    assert classifica(tmp_path)[nome][0] == "proibido"


def test_historico_do_git():
    """Arquivo proibido que já entrou no histórico continua público, mesmo apagado."""
    r = subprocess.run(["git", "log", "--all", "--name-only", "--pretty=format:"], cwd=RAIZ, capture_output=True, text=True)
    if r.returncode or not (RAIZ / ".git").exists():
        pytest.skip("ainda não há histórico do Git")
    from classifica_arquivos import PDF_OK, PROIBIDO, casa
    ruins = [c for c in set(r.stdout.split("\n")) - {""} if any(casa(c, p) for p in PROIBIDO.values()) or (c.lower().endswith(".pdf") and not casa(c, PDF_OK))]
    assert not ruins


def ancora(t):
    return re.sub(r"[^\w\- ]", "", t.lower()).strip().replace(" ", "-")


def test_links_dos_documentos():
    falhas = []
    for f in RAIZ.rglob("*.md"):
        if IGNORAR & set(f.relative_to(RAIZ).parts) or "fontes_listas" in f.parts:
            continue
        for alvo in re.findall(r"\]\(([^)\s]+)\)", f.read_text(encoding="utf-8")):
            if alvo.startswith(("http://", "https://", "mailto:")):
                continue
            caminho, _, anc = alvo.partition("#")
            destino = (f.parent / urllib.parse.unquote(caminho)) if caminho else f
            if not destino.exists():
                falhas.append(f"{f.name}: {alvo}")
            elif anc and anc not in {ancora(h) for h in re.findall(r"^#+ (.+)$", destino.read_text(encoding="utf-8"), flags=re.M)}:
                falhas.append(f"{f.name}: âncora {alvo}")
    assert not falhas


def test_readme_em_dia():
    from gera_readme import texto
    t = (RAIZ / "README.md").read_text(encoding="utf-8")
    assert t == texto(t), "rode python scripts/gera_readme.py"


def test_dicionario_em_dia():
    from gera_dicionario import texto
    assert (RAIZ / "docs/dicionario-de-dados.md").read_text(encoding="utf-8") == texto(), "rode python scripts/gera_dicionario.py"


def test_encontros_completos():
    es = encontros()
    assert len(es) == 18 and sum(len(e["aulas"]) for e in es) == 36
    falta = [e["id"] for e in es if not e["pdf"]] + [x["codigo"] for e in es for x in e["laboratorios"] + e["notebooks"] if not x["arquivo"]]
    assert not falta
    assert len({x["codigo"] for e in es for x in e["laboratorios"]}) == 18 and len({x["codigo"] for e in es for x in e["notebooks"]}) == 27


def test_aulas_json_sem_respostas():
    d = json.loads((RAIZ / "planejamento/aulas.json").read_text(encoding="utf-8"))
    assert not {"resp", "resposta", "exercicio", "ex"} & {k for a in d["aulas"] for k in a}


def test_pesos_da_atividade_vivencial():
    """60 + 30 + 10, no roteiro e na rubrica."""
    t = (RAIZ / "atividade_vivencial/roteiro_otimizado.md").read_text(encoding="utf-8")
    assert "60% (com o Canvas)" in t and "| 30% |" in t and "| 10% |" in t
    r = (RAIZ / "atividade_vivencial/rubrica_avaliacao.md").read_text(encoding="utf-8")
    assert all(p in r for p in ("60", "30", "10"))


def test_laboratorios_sem_internet():
    for f in RAIZ.glob("unidades/*/laboratorios/*.html"):
        assert not re.search(r'<(?:script|link|img|iframe)[^>]+(?:src|href)="https?:', f.read_text(encoding="utf-8")), f.name


def test_licencas():
    """O texto completo das licenças está aqui, e os arquivos que circulam sozinhos dizem qual é a deles."""
    assert (RAIZ / "licencas/MIT.txt").read_text(encoding="utf-8").startswith("MIT License\n\nCopyright (c) 2026 Júlio Peixoto")
    assert "Attribution-NonCommercial-ShareAlike 4.0 International" in (RAIZ / "licencas/CC-BY-NC-SA-4.0.txt").read_text(encoding="utf-8")
    for f in [*RAIZ.glob("unidades/*/laboratorios/*.html"), *RAIZ.glob("unidades/*/notebooks/*.ipynb")]:
        assert "licenses/by-nc-sa/4.0" in f.read_text(encoding="utf-8"), f.name
    assert not [f for f in ("README.md", "LICENSE.md", "site/config.json") if "todos os direitos reservados" in (RAIZ / f).read_text(encoding="utf-8").lower()]
