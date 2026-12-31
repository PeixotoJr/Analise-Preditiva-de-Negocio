"""Os números dos slides são a saída do código?
1. Executa de novo cada código mostrado nos slides e compara com a saída gravada em slides/dados.
2. Confere se os números centrais estão na saída e também no texto do slide."""
import contextlib
import io
import os
import re
import shutil
import warnings

import pytest
from comparacao import diferencas
from executa_codigos import PASTAS, celulas

ENCONTROS = {}
for _u in PASTAS:
    for _n, _c in celulas(_u).items():
        ENCONTROS.setdefault(_n.split("_")[0], []).append((_u, _n, _c))
# Prophet: até 5% entre versões e sistemas. SARIMA: até 10% entre processadores (docs/convencoes-de-calculo.md)
MARGEM = {"e5_pr": .05, "e5_g": .05, "e5_f": .1, "e5_ch": .1, "e15_c": .01}


@pytest.mark.parametrize("enc", sorted(ENCONTROS, key=lambda e: int(e[1:])))
def test_saida_gravada(enc, tmp_path):
    amb, falhas, raiz = {}, [], os.getcwd()
    shutil.copytree("datasets", tmp_path / "d")                # o que os códigos gravam não fica no repositório
    os.chdir(tmp_path / "d")
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            for u, nome, codigo in ENCONTROS[enc]:
                tela = io.StringIO()
                with contextlib.redirect_stdout(tela):
                    exec(compile(codigo, nome, "exec"), amb)
                pasta = f"{raiz}/unidades/{PASTAS[u]}/slides/dados"
                with open(f"{pasta}/{nome}.txt", encoding="utf-8") as f:
                    falhas += [f"{nome}: {d}" for d in diferencas(f.read(), tela.getvalue(), MARGEM.get(nome, 0))]
                with open(f"{pasta}/{nome}.py", encoding="utf-8") as f:
                    falhas += [] if f.read() == codigo else [f"{nome}: o código do slide não é o de codigos_unidade{u}.py"]
    finally:
        os.chdir(raiz)
    assert not falhas, "\n".join(falhas)


# encontro, célula, o que a saída mostra, o que o slide diz
PARES = [
    (3, "e3_e", "divulgacao_mil 5.135", "5,135"), (3, "e3_e", "fluxo_dia 0.096", "0,096"), (3, "e3_e", "area_m2 0.263", "0,263"), (3, "e3_e", "shopping 44.924", "44,924"), (3, "e3_e", "Intercepto: 34.5", "34,5"),
    (5, "e5_f", "SARIMA + campanha MAE=19.4 MAPE=2.5%", "SARIMA + campanha} & \\textbf{19,4}"), (5, "e5_g", "SARIMA + campanha 24 previsões, MAE = 16.7", "16,7"),
    (7, "e7_a", "Cancelamentos: 9.6 % | teste: 900 clientes, 86 cancelam", "3.000 clientes, e \\textbf{9,6\\%} cancelam"), (7, "e7_a", "86 cancelam", "\\textbf{86} vão cancelar"),
    (10, "e10_a", "K=4 inércia= 98 silhueta=0.64", "0,64, está em K = 4"), (10, "e10_d", "6.8 13.", "6,8"),
    (11, "e11_a", "-1 16 0 176 1 116 2 92", "176, 116 e 92 entregas, e \\textbf{16} isoladas"),
    (12, "e12_a", "renda_media 0.47", "Renda & 0,47"), (12, "e12_b", "M061 5.7", "Nota do M061 & 5,7"), (12, "e12_d", "Z do 40: 2.03", "2{,}03"),
    (13, "e13_b", "Isolation Forest fraudes entre os 40 alertas: 24", "(24,2)"), (13, "e13_b", "LOF fraudes entre os 40 alertas: 34", "(34,3)"), (13, "e13_e", "fralda -> lenço umedecido 0.06 0.59 5.65", "lenço & 5,65"),
    (14, "e14_b", "Modelo, 0,22 ofertas=100 cancelariam=34 R$ 1060", "R\\$ 1.060"), (14, "e14_b", "Regra atual ofertas=204 cancelariam=40 R$ -480", "R\\$ 480 \\textbf{negativos}"),
    (16, "e16_c", "41 clientes na lista", "41 clientes"), (17, "e17_a", "razão B/A = 0.42", "\\textbf{0,42}"), (17, "e17_b", "Sem distância: razão=0.70", "\\textbf{0,70}"),
]


@pytest.mark.parametrize("enc,cel,saida,slide", PARES, ids=[f"{c}-{s[:25]}" for _, c, s, _ in PARES])
def test_numero_no_slide(enc, cel, saida, slide):
    import glob
    with open(glob.glob(f"unidades/*/slides/dados/{cel}.txt")[0], encoding="utf-8") as f:
        assert " ".join(saida.split()) in " ".join(f.read().split()), "o número não está na saída do código"
    with open(glob.glob(f"unidades/*/slides/encontro{enc:02d}_*.tex")[0], encoding="utf-8") as f:
        assert slide in f.read(), "o número não está no slide"


# Quantas vezes cada número central aparece no encontro. Trocar só uma delas deixa o slide incoerente.
VEZES = [
    (3, "5,135", 1), (3, "0,096", 5), (3, "0,263", 4), (3, "44,924", 1), (5, "19,4", 1), (5, "16,7", 2), (5, "29,4", 3),
    (5, "79,7", 2), (7, "9,6", 2), (7, "86", 3), (10, "0,64", 3), (10, "6,8", 2), (11, "176", 1), (11, "16", 2), (12, "5,7", 2),
    (12, "91", 1), (13, "5,65", 1), (14, "1.060", 5), (14, "480", 2), (14, "0,222", 1), (16, "41", 4), (17, "0,42", 3),
    (17, "0,70", 3),
]


@pytest.mark.parametrize("enc,numero,vezes", VEZES, ids=[f"e{e}-{n}" for e, n, _ in VEZES])
def test_mesmo_numero_em_todo_o_encontro(enc, numero, vezes):
    """Falhou depois de uma edição proposital do slide? Confira as outras ocorrências e atualize a contagem."""
    import glob
    with open(glob.glob(f"unidades/*/slides/encontro{enc:02d}_*.tex")[0], encoding="utf-8") as f:
        t = f.read().replace("{,}", ",")
    assert len(re.findall(rf"(?<![\d.,]){re.escape(numero)}(?!\d|[.,]\d)", t)) == vezes


def test_celulas_citadas_existem():
    """Todo \\cod{x} e \\codsaida{x} do slide tem o arquivo correspondente."""
    import glob
    falta = []
    for f in glob.glob("unidades/*/slides/encontro*.tex"):
        with open(f, encoding="utf-8") as a:
            for cmd, n in re.findall(r"\\(cod|codsaida)\{(e\d+_\w+)\}", a.read()):
                arq = f"{os.path.dirname(f)}/dados/{n}.{'py' if cmd == 'cod' else 'txt'}"
                falta += [] if os.path.exists(arq) else [arq]
    assert not falta
