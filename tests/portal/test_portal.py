"""O portal: páginas completas, nenhum link quebrado, nada indevido e acessibilidade (WCAG 2.1 AA, com o axe)."""
import html
import re
import sys
import urllib.parse

import pytest
from catalogo import RAIZ, encontros
from classifica_arquivos import classifica

sys.path.insert(0, str(RAIZ / "site"))
from gera_site import Site  # noqa: E402

PAGINAS = ["index.html", "plano.html", "encontros/index.html", "encontros/01.html", "encontros/08.html", "encontros/18.html", "laboratorios/index.html", "notebooks/index.html", "dados.html",
           "listas/index.html", "listas/lista-2.html", "projeto/index.html", "projeto/roteiro.html", "projeto/checkpoints.html", "projeto/rubrica.html", "projeto/canvas.html", "referencias.html",
           "apoio/perguntas.html", "apoio/notacao.html", "apoio/convencoes.html", "404.html"]
COM = {"repositorio": "professor/analise-preditiva-negocios", "endereco": "https://professor.github.io/analise-preditiva-negocios/"}


@pytest.fixture(scope="module", params=["sem_repositorio", "com_repositorio"])
def site(request, tmp_path_factory):
    """O portal antes e depois de informar o repositório no GitHub."""
    return Site(tmp_path_factory.mktemp(request.param) / "_site", COM if request.param == "com_repositorio" else {"repositorio": None, "endereco": None}).gera()


def paginas(s):
    return sorted(s.saida.rglob("*.html"))


def test_links_e_ancoras(site):
    falhas, ids = [], {}
    for f in paginas(site):
        t = f.read_text(encoding="utf-8")
        ids[f.resolve()] = set(re.findall(r'\bid="([^"]+)"', t))
    for f in paginas(site):
        t = re.sub(r"<script.*?</script>", "", f.read_text(encoding="utf-8"), flags=re.S)
        for alvo in re.findall(r'(?:href|src)="([^"]*)"', t):
            alvo = html.unescape(alvo)
            if alvo.startswith(("http", "data:", "mailto:")) or f.name == "404.html":
                continue
            c, _, a = alvo.partition("#")
            d = (f.parent / urllib.parse.unquote(c)).resolve() if c else f.resolve()
            if not d.is_file():
                falhas.append(f"{f.relative_to(site.saida)}: {alvo}")
            elif a and a not in ids.get(d, set()):
                falhas.append(f"{f.relative_to(site.saida)}: âncora {alvo}")
    assert not falhas


def test_paginas_completas(site):
    for x in encontros():
        t = (site.saida / f"encontros/{x['encontro']:02d}.html").read_text(encoding="utf-8")
        for parte in ("O que você vai aprender", "Materiais", "Exercícios", "No projeto do grupo", "Para ler mais"):
            assert parte in t
        assert all(m["codigo"] in t for m in x["laboratorios"] + x["notebooks"])
        assert "slides/" in t and "listas/lista-" in t
        assert all(f"<strong>{m}, na aula {a}.</strong>" in t for m, a in x["projeto"])
    assert len(list(site.saida.glob("slides/*.pdf"))) == 18 and len(list(site.saida.glob("dados/*.csv"))) == 18 and len(list(site.saida.glob("notebooks/*.ipynb"))) == 27
    vazias = [f.name for f in paginas(site) if re.search(r"\bNone\b|\{\{|\bnan\b|<li></li>|em desenvolvimento|em preparação|a definir", re.sub(r"<script.*?</script>|<style.*?</style>", "", f.read_text(encoding="utf-8"), flags=re.S))]
    assert not vazias


def test_so_o_que_e_publico(site):
    c = classifica(RAIZ)
    assert not [o for o in site.copias if c[o][0] != "público"]
    assert not any("libs/" in o for o in site.copias)
    assert len(list(site.saida.glob("laboratorios/*_*.html"))) == 18 and len(list(site.saida.glob("projeto/*.docx"))) == 3 and (site.saida / "projeto/canvas.html").exists()
    ruins = {k: m for k, (s, m) in classifica(site.saida).items() if s == "proibido" and not k.startswith("slides/")}
    assert not ruins


def test_colab_so_depois_de_publicado(site):
    t = (site.saida / "notebooks/index.html").read_text(encoding="utf-8")
    elos = re.findall(r'href="(https://colab\.research\.google\.com/github/[^"]+)"', t)
    assert len(elos) == (27 if site.cfg["repositorio"] else 0)
    for u in elos:
        assert (RAIZ / u.split("/blob/main/")[1]).exists()


def test_sem_rastreador_nem_recurso_externo(site):
    for f in paginas(site):
        t = f.read_text(encoding="utf-8")
        assert not re.search(r'<(?:script|img|iframe|link)[^>]+(?:src|href)="(?:https?:)?//', t), f.name
        if "laboratorios/" not in f.as_posix() or f.name == "index.html":
            assert "<script" not in t, f.name


def test_laboratorio_volta_ao_portal(site):
    for f in site.saida.glob("laboratorios/*_*.html"):
        t = f.read_text(encoding="utf-8")
        assert t.count('class="volta naoimprime"') == 1 and "../index.html" in t and "../encontros/" in t


# ---------- no navegador
@pytest.fixture(scope="module")
def pagina():
    api = pytest.importorskip("playwright.sync_api")
    with api.sync_playwright() as p:
        n = p.chromium.launch()
        yield lambda larg: n.new_page(viewport={"width": larg, "height": 900})
        n.close()


@pytest.fixture(scope="module")
def pronto(tmp_path_factory):
    return Site(tmp_path_factory.mktemp("axe") / "_site", COM).gera().saida


LABS = sorted(f.name for f in RAIZ.glob("unidades/*/laboratorios/*.html"))


@pytest.mark.parametrize("largura", [1280, 390])
@pytest.mark.parametrize("caminho", PAGINAS + [f"laboratorios/{f}" for f in LABS])
def test_acessibilidade(pagina, pronto, caminho, largura):
    axe = pytest.importorskip("axe_playwright_python.sync_playwright").Axe()
    pg = pagina(largura)
    pg.goto((pronto / caminho).as_uri())
    pg.wait_for_timeout(250)
    r = axe.run(pg, options={"runOnly": {"type": "tag", "values": ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"]}}).response
    sobra = pg.evaluate("document.documentElement.scrollWidth-innerWidth")
    pg.close()
    falhas = [f"{v['id']}: {v['help']} | {n['target']} | {n['html'][:120]}" for v in r["violations"] for n in v["nodes"][:3]]
    assert not falhas, "\n".join(falhas)
    assert sobra <= 0, f"a página passa {sobra} px da tela"


def test_indice_traz_todos_os_laboratorios(site):
    """Cada laboratório aparece uma vez na lista das unidades e nenhuma vez repetido na mesma técnica."""
    unidades, tecnicas = (site.saida / "laboratorios/index.html").read_text(encoding="utf-8").split("<h2>Por técnica</h2>")
    for c in site.labs:
        assert unidades.count(f'aria-label="Baixar o laboratório {c}"') == 1 or len(re.findall(rf'class="cod">{c}<', unidades)) == 1, c
    for linha in re.findall(r"<tr>.*?</tr>", tecnicas):
        achados = re.findall(r">((?:U1-[AB])|H\d\d)</a>", linha)
        assert len(achados) == len(set(achados)), achados
