"""Abre os 18 laboratórios no navegador: sem erro, sem rolagem lateral no celular e com os mesmos números do Python."""
import glob
import itertools
import os
import re
import subprocess
import sys

import numpy as np
import pytest

LABS = sorted(glob.glob("unidades/*/laboratorios/*.html"))
# Valores conferidos por scripts/confere_laboratorios.py em 30/12/2026. Só podem aumentar.
MINIMO = 443


@pytest.fixture(scope="module")
def navegador():
    api = pytest.importorskip("playwright.sync_api")
    with api.sync_playwright() as p:
        n = p.chromium.launch()
        yield n
        n.close()


def abre(nav, arquivo, largura=1200):
    pg = nav.new_page(viewport={"width": largura, "height": 900})
    pg.erros = []
    pg.on("pageerror", lambda e: pg.erros.append(str(e)))
    pg.on("request", lambda r: pg.erros.append(f"pediu {r.url}") if r.url.startswith("http") else None)
    pg.goto("file://" + os.path.abspath(arquivo))
    pg.wait_for_timeout(300)
    return pg


def poe(pg, **c):
    for i, v in c.items():
        pg.evaluate("([i,v])=>{const e=document.getElementById(i);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}", [i, v])


def numero(t):
    return float(re.search(r"\d[\d.]*(?:,\d+)?", t)[0].replace(".", "").replace(",", "."))


def test_sao_dezoito():
    assert len(LABS) == 18


@pytest.mark.parametrize("largura", [1200, 390])
@pytest.mark.parametrize("arq", LABS, ids=[os.path.basename(a)[:7] for a in LABS])
def test_abre_sem_erro(navegador, arq, largura):
    pg = abre(navegador, arq, largura)
    sobra = pg.evaluate("document.documentElement.scrollWidth-innerWidth")
    pg.close()
    assert not pg.erros
    assert sobra <= 0, f"a página passa {sobra} px da tela"


def test_h01_a_h16_iguais_ao_python():
    pytest.importorskip("playwright.sync_api")
    r = subprocess.run([sys.executable, "-B", "scripts/confere_laboratorios.py"], capture_output=True, text=True)
    total, dif = map(int, re.search(r"Total: (\d+) comparações, (\d+) diferentes", r.stdout + r.stderr).groups())
    assert r.returncode == 0 and dif == 0, r.stdout[-2000:]
    assert total >= MINIMO, "a cobertura diminuiu"


DEM, PREV = np.array([90, 110, 100, 120, 80]), np.array([95, 108, 102, 114, 85])


def custo(compra, sobra, falta):
    return int((np.maximum(compra - DEM, 0) * sobra + np.maximum(DEM - compra, 0) * falta).sum())


def test_u1a_custos(navegador):
    pg = abre(navegador, next(a for a in LABS if "u1a" in a))
    for (cs, cf), fixa, margem in itertools.product([(4, 10), (10, 4), (1, 20)], [60, 100, 110, 133], [-20, 0, 2, 30]):
        poe(pg, cs=cs, cf=cf, fixa=fixa, margem=margem)
        assert numero(pg.inner_text("#tf")) == custo(fixa, cs, cf)
        assert numero(pg.inner_text("#tp")) == custo(PREV + margem, cs, cf)
    pg.close()


def test_u1a_respostas(navegador):
    """O bloco Conferir: 110 custa 340, 100 custa 420, e a margem de 2 custa 112."""
    fixas, margens = {q: custo(q, 4, 10) for q in range(60, 141)}, {m: custo(PREV + m, 4, 10) for m in range(-20, 31)}
    assert min(fixas, key=fixas.get) == 110 and fixas[110] == 340 and fixas[100] == 420
    assert min(margens, key=margens.get) == 2 and margens[2] == 112
    trocado = {q: custo(q, 10, 4) for q in range(60, 141)}
    assert min(trocado, key=trocado.get) < 110
    pg = abre(navegador, next(a for a in LABS if "u1a" in a))
    t = " ".join(pg.eval_on_selector("#p1 details", "e=>e.textContent").split())
    pg.close()
    assert "110" in t and "R$ 340" in t and "R$ 420" in t and "R$ 112" in t


def test_u1a_simulacao(navegador):
    """Na simulação de 200 dias, previsão perfeita custa zero, e o custo cresce com o erro."""
    pg = abre(navegador, next(a for a in LABS if "u1a" in a))
    c = []
    for e in (0, 10, 20, 40):
        poe(pg, erro=e)
        c.append(numero(pg.inner_text("#cprev")))
        compensa = c[-1] < numero(pg.inner_text("#cfixo"))
        assert pg.inner_text("#veredito").startswith("Compensa" if compensa else "Não compensa")
    pg.close()
    assert c[0] == 0 and c == sorted(c)


def test_u1a_vazamento(navegador):
    pg = abre(navegador, next(a for a in LABS if "u1a" in a))
    for i in range(7):
        pg.click(f"#tempo button[data-i='{i}'][data-s='{1 if i < 3 else 0}']")
    pg.click("#confere")
    assert pg.inner_text("#rtempo").startswith("Sete de sete")
    poe(pg, dia=6)
    assert (pg.inner_text("#disp"), pg.inner_text("#segura")) == ("4 de 7", "25 de 30")
    pg.close()


SEMANAS = [2, 2, 4, 3, 2, 2]                               # duração de cada fase, em um projeto de 15 semanas
CARTOES = [2, 0, 3, 4, 1, 5, 0, 2, 4, 1, 5, 3]             # fase certa de cada cartão da pousada


def test_u1b_refazer(navegador):
    pg = abre(navegador, next(a for a in LABS if "u1b" in a))
    assert sum(SEMANAS) == 15
    for a, b in itertools.product(range(6), range(6)):
        poe(pg, nasce=a, achado=b)
        t = pg.inner_text("#refaz")
        assert t == "–" if b < a else numero(t) == sum(SEMANAS[a:b + 1])
    pg.close()


def test_u1b_cartoes_e_canvas(navegador):
    pg = abre(navegador, next(a for a in LABS if "u1b" in a))
    poe(pg, **{f"c{i}": f for i, f in enumerate(CARTOES)})
    pg.click("#confere")
    assert pg.inner_text("#placar") == "12 de 12 certos."
    poe(pg, tipo="tempo", alvo="a venda", uni="cada loja", hor="nas próximas 4 semanas", dec="definir a compra")
    assert "Qual será a venda de cada loja, nas próximas 4 semanas, para definir a compra?" in pg.inner_text("#folha")
    assert pg.inner_text("#revisa").count("reveja") == 0
    pg.close()
