"""Os fluxos do GitHub, a configuração do repositório e a busca da base no Colab."""
import json
import re
import shutil
import subprocess
import sys

import pytest
from catalogo import RAIZ
from monta_notebooks import PEDE, com_busca, monta

yaml = pytest.importorskip("yaml")
FLUXOS = {f.stem: yaml.safe_load(f.read_text(encoding="utf-8")) for f in (RAIZ / ".github/workflows").glob("*.yml")}
CONFERENCIAS = {"python", "slides", "laboratorios", "publicacao"}


def test_so_publica_depois_de_tudo():
    j = FLUXOS["portal"]["jobs"]
    assert set(j["publicar"]["needs"]) == CONFERENCIAS and "main" in j["publicar"]["if"]
    for c in CONFERENCIAS:
        assert j[c]["uses"] == f"./.github/workflows/{c}.yml"
        gatilhos = FLUXOS[c][True]                                     # em YAML, a palavra "on" vira True
        assert "workflow_call" in gatilhos and "pull_request" in gatilhos


def test_permissoes_minimas():
    for nome, f in FLUXOS.items():
        assert f["permissions"] == {"contents": "read"}, nome
        for j, t in f["jobs"].items():
            assert "permissions" not in t or (nome, j) == ("portal", "publicar")
            for p in t.get("steps", []):
                assert re.fullmatch(r"actions/[\w-]+@v\d+", p.get("uses", "actions/x@v1")), "só ações do próprio GitHub"


def test_toda_pasta_de_teste_roda_em_algum_fluxo():
    comandos = " ".join(p.get("run", "") for f in FLUXOS.values() for j in f["jobs"].values() for p in j.get("steps", []))
    pastas = {p.name for p in (RAIZ / "tests").iterdir() if p.is_dir() and list(p.glob("test_*.py"))}
    assert pastas and all(f"tests/{p}" in comandos for p in pastas)
    assert "scripts/confere_slides.py" in comandos and "scripts/classifica_arquivos.py" in comandos


def test_modelos_de_issue():
    fs = [f for f in (RAIZ / ".github/ISSUE_TEMPLATE").glob("*.yml") if f.name != "config.yml"]
    assert len(fs) == 4
    for f in fs:
        m = yaml.safe_load(f.read_text(encoding="utf-8"))
        assert m["name"] and m["description"] and all(c["type"] in {"markdown", "input", "textarea", "dropdown", "checkboxes"} for c in m["body"])
        ids = [c["id"] for c in m["body"] if c["type"] != "markdown"]
        assert len(ids) == len(set(ids))


FONTES = sorted((RAIZ / "fontes_notebooks").glob("*.py"))


@pytest.mark.parametrize("fonte", FONTES, ids=lambda f: f.stem[4:7])
def test_botao_e_busca(fonte):
    """Com o repositório informado, todo notebook ganha o botão e busca a base; sem ele, só pede o arquivo."""
    nb, destino = monta(fonte, "professor/disciplina")
    codigo = "\n".join(c["source"] for c in nb.cells if c["cell_type"] == "code")
    assert f"github/professor/disciplina/blob/main/{destino.as_posix()}" in nb.cells[0]["source"]
    assert codigo.count("raw.githubusercontent.com/professor/disciplina/main/datasets/") == 1 and "files.upload()" in codigo
    compile(re.sub(r"^\s*[!%].*$", "", codigo, flags=re.M), fonte.name, "exec")
    puro = "\n".join(c["source"] for c in monta(fonte)[0].cells)
    assert "colab-badge" not in puro and "githubusercontent" not in puro and len(PEDE.findall(puro)) == 1


def test_a_busca_traz_a_base(tmp_path, monkeypatch):
    codigo = 'import os\nfor arquivo in ["lojas.csv", "cestas.csv"]:\n    if not os.path.exists(arquivo):\n        from google.colab import files\n        files.upload()\n'
    novo = com_busca(codigo, (RAIZ / "datasets").as_uri() + "/")
    monkeypatch.chdir(tmp_path)
    exec(compile(novo, "busca", "exec"), {})
    assert (tmp_path / "lojas.csv").read_bytes() == (RAIZ / "datasets/lojas.csv").read_bytes() and (tmp_path / "cestas.csv").exists()


def test_configurar_o_repositorio(tmp_path):
    """O script muda a configuração, os 27 notebooks, o README e o portal, e recusa endereço mal escrito."""
    r = tmp_path / "r"
    shutil.copytree(RAIZ, r, ignore=shutil.ignore_patterns("build", "_site", ".git", "__pycache__", ".pytest_cache", ".ruff_cache"))
    ruim = subprocess.run([sys.executable, "-B", "scripts/configura_repositorio.py", "https://github.com/a/b"], cwd=r, capture_output=True, text=True)
    assert ruim.returncode and "usuario/nome" in ruim.stderr
    ok = subprocess.run([sys.executable, "-B", "scripts/configura_repositorio.py", "Professor-X/disciplina"], cwd=r, capture_output=True, text=True)
    assert ok.returncode == 0, ok.stderr
    c = json.loads((r / "site/config.json").read_text(encoding="utf-8"))
    assert c["repositorio"] == "Professor-X/disciplina" and c["endereco"] == "https://professor-x.github.io/disciplina/"
    assert sum("Professor-X/disciplina" in f.read_text(encoding="utf-8") for f in r.glob("unidades/*/notebooks/*.ipynb")) == 27
    assert (r / "README.md").read_text(encoding="utf-8").count("([Colab](") == 27
    assert "Abrir no Colab" in (r / "_site/notebooks/index.html").read_text(encoding="utf-8")
