"""As quatro listas: números, gabaritos e cobertura."""
import re

import pytest
from calcula_listas import UNIDADES
from catalogo import RAIZ
from monta_listas import br, monta, questoes

FONTES = sorted((RAIZ / "fontes_listas").glob("lista_*.md"))


def texto(n):
    return next((RAIZ / "listas").glob(f"lista_0{n}_*.md")).read_text(encoding="utf-8")


def test_sao_quatro():
    assert len(FONTES) == 4 and set(UNIDADES) == {1, 2, 3, 4}


@pytest.mark.parametrize("fonte", FONTES, ids=lambda f: f.stem[:8])
def test_montada_e_em_dia(fonte):
    t, _, _ = monta(fonte)
    assert t == (RAIZ / "listas" / fonte.name).read_text(encoding="utf-8"), "rode python scripts/monta_listas.py"


@pytest.mark.parametrize("n", UNIDADES)
def test_estrutura(n):
    t = texto(n)
    q = questoes(t)
    assert 8 <= len(q) <= 12 and [x[0] for x in q] == list(range(1, len(q) + 1))
    assert t.count("<details>") == t.count("</details>") == len(q) == t.count("\n### ")
    tipos = {x[3].split(" (")[0] for x in q}
    assert {"conta à mão", "leitura de resultado", "decisão de negócio"} <= tipos
    assert "projeto" in tipos or "Para o projeto" in t


@pytest.mark.parametrize("n", UNIDADES)
def test_estilo_enade(n):
    """Situação, comando, itens abertos que somam 10 pontos e padrão de resposta com critério de correção."""
    comando = re.compile(r"[Ff]aça o que se pede nos itens a seguir\.|Aborde os aspectos a seguir\.")
    for q in re.split(r"^### ", texto(n), flags=re.M)[1:]:
        enunciado, padrao = q.split("<details>")
        nome = q.split("\n")[0]
        assert len(comando.findall(enunciado)) == 1, nome
        itens = re.findall(r"^([a-e])\) (.+) \(valor: (\d,\d) pontos?\)$", enunciado, flags=re.M)
        assert [i[0] for i in itens] == list("abcde"[:len(itens)]) and len(itens) >= 2, nome
        assert len(re.findall(r"^[a-e]\) ", enunciado, flags=re.M)) == len(itens), nome
        assert sum(float(i[2].replace(",", ".")) for i in itens) == 10, nome
        assert "**Para se corrigir:**" in padrao and "Padrão de resposta" in padrao, nome
        if "Não há resposta única" not in padrao:
            assert re.findall(r"^([a-e])\) ", padrao, flags=re.M) == [i[0] for i in itens], nome


def test_todo_encontro_tem_questao():
    assert {e for n in UNIDADES for _, _, enc, _ in questoes(texto(n)) for e in enc} == set(range(1, 19))


def test_formato_brasileiro():
    assert (br(1234.5, 1), br(-.04, 1), br(-2.5, 1), br(26800)) == ("1.234,5", "0,0", "−2,5", "26.800")


# Contas refeitas à mão, sem usar calcula_listas.py: (lista, conta, trecho que deve aparecer)
A_MAO = [
    (1, 5 * 2 + 10 * 5 + 15 * 2 + 15 * 5 + 0 == 165, "**R$ 165**"), (1, 2 * 5 + 3 * 2 + 5 * 2 + 4 * 5 + 1 * 2 == 48, "**R$ 48**"),
    (2, (300 + 340 + 360 + 2000) / 4 == 750, "Média: 750"), (2, (-1.5 * -4 + -.5 * -1 + .5 * 1 + 1.5 * 4) / 5 == 2.6, "**2,6**"), (2, 14 - 2.6 * 2.5 == 7.5, "**7,5**"),
    (2, round(1 / (1 - .96)) == 25, "**25**"), (2, 60 / (60 + 20 + 45) == .48, "F1 = **0,48**"), (2, 56 * 400 + 8 * 80 == 23040, "R$ 23.040"), (2, 21 * 400 + 96 * 80 == 16080, "R$ 16.080"), (2, 56 * 150 + 8 * 120 == 9360, "R$ 9.360"),
    (3, (100 ** 2 + 35 ** 2) ** .5 < 107, "Beto: 106"), (3, 1 + 1 + 4 + 0 + 4 == 10, "= **10**"), (3, 15 * 300 - 50 * 20 == 3500, "R$ 3.500"), (3, (40 / 80) / (100 / 400) == 2, "= **2**"), (3, 6.75 + 1.5 * 1.5 == 9, "= **9**"),
    (4, round(15 / (.25 * 200), 2) == .3, "**0,30**"), (4, 41 * 60 - 1380 == 1080, "**R$ 1.080**"), (4, 1380 - 41 * 30 == 150, "**−R$ 150**"), (4, .45 / .8 == .5625, "**0,56**"), (4, round(.8 * .8 * 200) - 90 == 38, "faltam **38**"),
    (4, 146 / 47 < 5 and 148 / 36 < 5 and 140 / 26 > 5, "**Aldeota e Iracema**"),
]


@pytest.mark.parametrize("n,certo,trecho", A_MAO, ids=[f"{n}-{t}" for n, _, t in A_MAO])
def test_conta_a_mao(n, certo, trecho):
    assert certo
    assert trecho in texto(n)


def test_sem_marca_esquecida():
    for n in UNIDADES:
        assert not re.search(r"\{\{|gabarito>|nan\b", texto(n))
