"""Os exemplos de docs/convencoes-de-calculo.md saem do código?"""
import pathlib

import pytest


@pytest.fixture(scope="module")
def r():
    from exemplos_convencoes import calcula
    return calcula()


def test_valores(r):
    assert (round(r["desvio_n1"], 1), round(r["desvio_n"], 1)) == (11.6, 10.6)
    assert (round(r["z_n1"], 2), round(r["z_n"], 2)) == (2.03, 2.23)
    assert r["quartis"] == [11.25, 12.75]
    assert round(r["soma_autovalores"], 2) == 8.04 and r["n_variaveis"] == 8 and r["n_municipios"] == 184
    assert [round(100 * v) for v in r["acumulada"]] == [45, 79, 91]
    assert (round(r["m061_mao"], 2), round(r["m061_exata"], 2), round(r["m061_exata"], 4)) == (5.76, 5.75, 5.7498)
    assert (r["logistica_sem"], r["logistica_padrao"]) == ([11, 8], [11, 7])
    assert (round(r["auc_juntas"], 2), round(r["auc_media"], 2)) == (.74, .73)


@pytest.mark.parametrize("texto", ["| 11,6 | 2,03 |", "| 10,6 | 2,23 |", "Q1 = 11,25 e Q3 = 12,75", "**8,04**", "45%, 79% e 91%", "5,7498", "| 11 | 8 |", "| 11 | 7 |", "| 0,74 |", "| 0,73 |", "20 ÷ 90"])
def test_documento(texto):
    assert texto in pathlib.Path("docs/convencoes-de-calculo.md").read_text(encoding="utf-8")
