"""Executa os 27 notebooks, com os valores originais e com as mudanças pedidas nos textos, e confere as Respostas.
Cada verificação é um par: (o que a célula deve mostrar, o que o bloco de Respostas diz). Espaços repetidos são ignorados."""
import re
import pytest
from executor import celulas, executa, respostas

CASOS = [
    ("N02", [("limite = 1000 ", "limite = 4000 ")], [
        ("43 clientes gastam mais de R$ 4000", "43 clientes gastam mais de R$ 4.000"), ("32 clientes para procurar", "32 clientes gastavam mais de R$ 2.000"),
        ("50% 71.5", "há até 71 dias"), ("max 287.0 36.0 6681.5", "R$ 6.682"), ("reta): -0.01", "(−0,01)")]),
    ("N04", [], [("120 combinações em 123 linhas", "123 linhas para 120 lojas"), ("Linhas totalmente repetidas: 3", "três linhas entraram duas vezes"),
                 ("fluxo_dia (9)", "9 valores ausentes"), ("max 1812.0", "dez vezes acima")]),
    ("N05", [], [("divulgacao_mil R2 no treino: 0.525 MAE no teste (R$ mil): 29.8", "divulgação e área erram R$ 29,8 mil"), ("sempre a média: 45.3", "R$ 45,3 mil"),
                 ("87.7 + 13.365 x", "R$ 13,4 mil"), ("vendas = 7.9 + 3.7 x", "7,9 + 3,7"), ("Previsão para 6 : 30.1", "a previsão é 30,1"), ("R2 0.109", "0,529 para 0,109"), ("12.78, R2 0.529", "0,529")]),
    ("N05", [('variavel = "divulgacao_mil"', 'variavel = "fluxo_dia"')], [("MAE no teste (R$ mil): 29.5", "o fluxo, R$ 29,5 mil")]),
    ("N05", [('variavel = "divulgacao_mil"', 'variavel = "area_m2"')], [("MAE no teste (R$ mil): 29.8", "divulgação e área erram R$ 29,8 mil")]),
    ("N06", [], [("B 4.0 0.856 17.130", "O B erra R$ 17,1 mil"), ("C 7.0 0.853 16.850", "o C, R$ 16,8 mil"), ("D 3.0 0.819 18.904", "erra R$ 18,9 mil"),
                 ("esperado: R$ 161 mil", "perto de R$ 161 mil"), ("L092 272.8 313.5 -40.7", "a L092 vendeu R$ 40,7 mil abaixo")]),
    ("N06", [('D = ["fluxo_dia", "area_m2", "shopping"]', 'D = ["divulgacao_mil", "area_m2", "shopping"]')], [("D 3.0 0.835 17.851", "o erro é de R$ 17,9 mil")]),
    ("N07", [], [("R2: 0.873", "de 0,873"), ("R2: 0.87 ", "para 0,870"), ("vagas -15.6 -7.9 -0.3 3.1", "é −0,3; com 5, já é 3,1"), ("R$ 535,374", "R$ 535 mil"), ("seguido de 33 zeros", "mais de 30 zeros")]),
    ("N08", [], [("set 0.907", "9% menos"), ("Diferença nas vendas: 8.2%", "8,2% mais"), ("sem a estação: -0.4%", "0,4% a menos"), ("vendas: valor p = 0.977", "0,977"), ("12 meses: valor p = 0.024", "0,024"),
                 ("0 0.982 1 1.045", "1,045; sem, 0,982")]),
    ("N09", [], [("Holt-Winters 29.4", "Holt-Winters (29,4)"), ("Embaralhada MAE = 49.0", "errar R$ 49 mil"), ("Temporal MAE = 94.7", "erra R$ 95 mil"),
                 ("Holt-Winters (previsões, MAE): (24, 31.4)", "24 previsões. Holt-Winters, 31,4"), ("Ingênua sazonal (previsões, MAE): (24, 61.1)", "61,1")]),
    ("N09", [("janela = 3 ", "janela = 5 ")], [("Média móvel (sua) 56.6", "cai para 56,6")]),
    ("N09", [("janela = 3 ", "janela = 12 ")], [("Média móvel (sua) 78.9", "sobe para 78,9")]),
    ("N11", [], [("(z): 0.4 Chance pela conta: 0.6 | pelo Python: 0.6", "com 60%"), ("Aprovar 158 21 0.13", "158 clientes são aprovados (13%"), ("Pedir entrada 123 35 0.28", "123 vão para a faixa do meio (28%)"),
                 ("Recusar 19 11 0.58", "19 são recusados (58%)"), ("0.5 19 11", "acha só 11 dos 67")]),
    ("N11", [("limiar = 0.5 ", "limiar = 0.4 ")], [("Pagou 213 20 Não pagou 51 16", "16 maus e **20 bons**. Outros 51")]),
    ("N11", [('{"atraso_dias": 30, "renda_comprometida": 50, "meses_cadastro": 12}', '{"atraso_dias": 5, "renda_comprometida": 20, "meses_cadastro": 36}')], [("pelo Python: 0.08", "tem 8%")]),
    ("N11", [('{"atraso_dias": 30, "renda_comprometida": 50, "meses_cadastro": 12}', '{"atraso_dias": 60, "renda_comprometida": 60, "meses_cadastro": 6}')], [("pelo Python: 0.91", "91%")]),
    ("N12", [], [("K= 1 acerto no treino=1.00 no teste=0.72", "acerta 72%"), ("KNN 24 54", "de 24 a 29"), ("Árvore 29 49", "de 24 a 29")]),
    ("N12", [("recusar = 78", "recusar = 50")], [("seriam cerca de 11", "cerca de 11"), ("KNN 19 31", "de 19 a 22"), ("Árvore 22 28", "de 19 a 22")]),
    ("N12", [("profundidade = 2", "profundidade = 3")], [("6 67 0.54", "54% cancelam"), ("10 80 0.48", "48% cancelam"), ("3 853 0.03", "3% cancelam")]),
    ("N13", [], [("Sem pesos 19 0.58 0.13", "19 avisados e recall de 13%"), ("Com pesos 259 0.23 0.70", "259 avisados e recall de 70%"), ("SVM 0.81 45", "de 39 a 45"), ("Boosting 0.79 39", "de 39 a 45")]),
    ("N13", [("avisar = 150", "avisar = 100")], [("SVM 0.81 35", "de 30 a 35"), ("KNN 0.76 30", "de 30 a 35"), ("Logística 0.81 34", "empata com a logística"), ("Árvore 0.74 34", "empata com a logística")]),
    ("N15", [], [("0.809 {", "0,809 da grade"), ("0.804 {", "chega a 0,804"), ("limiar 0.14: avisados=201 custo=R$ 24450 economia=43%", "o custo é R$ 24.450, 43% menor"), ("saldo: R$ 350", "só R$ 350"), ("empata: 39%", "em 39%"),
                 ("B 1085.8 1099.8", "1.099,8"), ("Seu 1085.1 1101.8", "1.085,1 contra 1.085,8")]),
    ("N15", [("custo_fp = 50 ", "custo_fp = 150 ")], [("limiar 0.18: avisados=118 custo=R$ 38600 economia=10%", "R$ 38.600, só 10% menor, com 118 avisados"), ("= 0.23", "para 0,23"), ("empata: 104%", "passa de 100%")]),
    ("N16", [], [("Manhattan: 7 Euclidiana: 5.0 Minkowski (p = 3): 4.5 Chebyshev: 4", "7; 5; 4,5 e 4"), ("['C094', 'C041', 'C049', 'C093', 'C026']", "C094, C041, C049, C093 e C026"), ("C093 C093 C066", "troca o C093 pelo C066"), ("C207 13", "o C207 entra")]),
    ("N16", [('escolhido = "C125"', 'escolhido = "C005"')], [("C044 C117", "inclui o C117"), ("Sem padronização: ['C013', 'C088', 'C297', 'C292', 'C025']", "só um dos cinco nomes")]),
    ("N17", [], [("renda_media 84.5", "84%"), ("internet_pct 0.2 40.9", "(41%)"), ("Em comum nas duas listas: 2 de 5", "só 2 dos 5"), ("Praia 88.60 1.00", "distância de 88,6"), ("Vale 66.33", "Vale (66,3)"),
                 ("Jaccard 1.00 ['açúcar', 'café', 'leite', 'pão']", "Jaccard de 1")]),
    ("N18", [], [("0 192.0 9.8 1852.2 75", "Em risco (192 dias"), ("2 16.9 23.1 5132.6 45 40.8", "41% da receita"), ("mal: 26 de 100 | a pior: 287.7", "26 das 100"), ("0 35 33 1 0", "33 fiéis com 35 em risco"), ("3 39 56 0 0", "56 com 39")]),
    ("N18", [("K = 4 ", "K = 3 ")], [("144.0 5.9 1028.0 165", "165 clientes")]),
    ("N18", [("K = 4 ", "K = 5 ")], [("24.2 9.0", "(9 e 14 compras"), ("24.7 14.2", "(9 e 14 compras")]),
    ("N19", [], [("4 97.99 0.64 58.79", "cai 59% de 3 para 4"), ("5 86.30 0.54 11.92", "só 12%"), ("C005 132 6 2430.55 0 0.23", "C005 (0,23)"), ("K=4 concordância média=1.00 pior caso=1.00", "nas 30 amostras"),
                 ("K=6 concordância média=0.79", "0,79"), ("4 11.75 0.43 38.90 0.96", "no máximo 0,43")]),
    ("N19", [('["recencia_dias", "compras_ano", "valor_ano"]', '["recencia_dias", "compras_ano"]')], [("4 72.42 0.59", "0,59"), ("3 144.12 0.55", "0,55 com três")]),
    ("N20", [], [("[1. 2. 5. 6.]", "1, 2, 5 e 6"), ("2.1 6.8 13.", "pula para 6,8 e para 13"), ("ward lojas por grupo: [7 8 9]", "7, 8 e 9"), ("single clientes por grupo: [ 1 44 75 180]", "emenda 180"), ("ward clientes por grupo: [45 75 90 90]", "45, 75, 90 e 90")]),
    ("N20", [("quantos = 3 ", "quantos = 2 ")], [("2 44 20 21 3 20 16", "(16 lojas)")]),
    ("N21", [], [("Grupos: 3 | ruído: 16", "16 casos isolados"), ("Do centro de distribuição: 6.3", "de 6,3"), ("apoio mais próximo: 2.5", "2,5 km"), ("ruído 20 0 172 1 116 2 92", "172, 116 e 92 entregas, com 20 isoladas")]),
    ("N21", [("raio = 1.0 ", "raio = 0.6 ")], [("Grupos: 7 | ruído: 42", "7 grupos no total, e o ruído sobe para 42")]),
    ("N21", [("(4.2, 0.6)]", "(4.2, 0.6), (-5.5, 7.5)]")], [("apoio mais próximo: 1.9", "cai para 1,9 km")]),
    ("N22", [], [("Melhor ângulo: 45 graus | variância 1.86 de 2 (93%)", "45 graus guardam 93%"), ("3 1.00 12.45 91.09", "guardam 91%"), ("leitos_turismo 0.03 -0.06 1.00", "sozinha"), ("empresas 253393.58 0.87", "empresas (0,87)")]),
    ("N22", [('retirar = []', 'retirar = ["renda_media"]')], [("0.34", "0,46 para 0,34")]),
    ("N22", [('"anos_estudo"   # Altere', '"populacao_mil"   # Altere')], [("(51%)", "só 51%")]),
    ("N23", [], [("M061", "M061 (renda de R$ 2.588"), ("M181", "M181"), ("M118", "M118")]),
    ("N23", [("n = 2  ", "n = 1  ")], [("0.72", "cai para 0,72")]),
    ("N24", [], [("último valor: 2.03", "o z é 2,03"), ("Z-score 2 IQR 3 contexto 6", "o Z-score acha 2, e o IQR, 3"), ("Antes média=27.2 desvio=12.6", "cai de 12,6"), ("Depois média=26.7 desvio=8.5", "para 8,5"), ("['09/05', '28/11']", "apontar o **09/05**")]),
    ("N24", [("limite_contexto = 5 ", "limite_contexto = 3.5 ")], [("contexto 7", "**um** dia a mais"), ("2026-11-12 27.1 qui 22.65", "R$ 27,1 mil contra R$ 22,7 mil")]),
    ("N25", [], [("(maior |z|) 8 de 60", "Z-score, 8."), ("Isolation Forest 24 de 60", "Isolation Forest, 24"), ("LOF 34 de 60", "LOF, 34 fraudes"), ("One-Class SVM 23 de 60", "One-Class SVM, 23"), ("200 42 158 7920", "(R$ 7.920)")]),
    ("N25", [("sem_madrugada = False", "sem_madrugada = True")], [("Isolation Forest 10 de 26", "Isolation Forest, 10"), ("LOF 7 de 26", "LOF, 7"), ("One-Class SVM 8 de 26", "One-Class SVM, 8"), ("(maior |z|) 5 de 26", "Z-score, 5.")]),
    ("N26", [], [("carne + cerveja carvão 0.05 0.76 5.97 3.78", "lift de 5,97, contra 3,78"), ("feijão + leite arroz 0.12 0.74 3.25 3.28", "(3,25 contra 3,28)"), ("leite 0.78", "78% das cestas"), ("média, 10.9 regras", "em média 11 regras")]),
    ("N26", [("suporte_minimo = 0.05", "suporte_minimo = 0.10")], [("15 de um item para um item", "com 0,10, somem fralda com lenço")]),
    ("N26", [("quantas = 100", "quantas = 1000")], [("média, 0.4 regras", "(0,4)")]),
    ("N28", [], [("Todos 900 86 -10260", "R$ 10.260"), ("(mais de 30 dias) 204 40 -480", "R$ 480"), ("limiar 0.22 100 34 1060", "rende R$ 1.060"), ("limiar 0.13 185 47 3350", "185 ofertas, com resultado de R$ 3.350"),
                 ("204 40 1920", "R$ 1.920"), ("menos logística: R$ 680 | faixa de 95%: de R$ -391 a R$ 1800", "−R$ 391 a R$ 1.800"), ("Provável 0.3 3030.0 24360.0 4.0", "em 4 meses"), ("Pessimista 0.2 -370.0", "R$ 370 por mês"),
                 ("entre 3% e 49%", "entre 3% e 49%")]),
    ("N28", [("valor = 500 ", "valor = 300 ")], [("Logística no limiar da conta (0.22): R$ 1060", "a logística rende R$ 1.060"), ("Floresta no limiar da conta (0.22): R$ 1050", "R$ 1.050")]),
    ("N28", [("clientes_no_piloto = 400", "clientes_no_piloto = 2000")], [("entre 19% e 39%", "de 19% a 39%"), ("menos de 20%: 4%", "cai para 4%")]),
    ("N31", [], [("4 de 400 clientes vão", "4 clientes vão"), ("41 clientes na planilha", "41 clientes passam"), ("jeito certo: 41 | do jeito errado: 46", "de 41 para 46"), ("em semanas -> ok: 11 clientes", "de 41 para 11"), ("dias_sem_comprar 21.35 2.87 0.13", "só 0,13")]),
    ("N31", [("minimo_de_dias = 0 ", "minimo_de_dias = 30 ")], [("jeito certo: 24 | do jeito errado: 11", "de 24 para **11**")]),
    ("N31", [('"meses_clube": (0, 120)', '"meses_clube": (0, 60)')], [("21 de 400 clientes vão", "são 21")]),
]
LENTOS = [
    ("N10", [], [("(0, 1, 1) AIC = -129.4", "tem o menor AIC"), ("SARIMA + campanha 19.4", "SARIMA com campanha, 19,4"), ("SARIMA 26.9", "SARIMA, 26,9"), ("SARIMA: de 789 para 723", "cerca de R$ 65 mil"), ("Ingênua sazonal MAE = 61.1", "61,1"), ("SARIMA + campanha MAE = 16.7", "16,7")]),
    ("N10", [("meses_teste = 12", "meses_teste = 6")], [("Holt-Winters 18.4", "Holt-Winters (18,4)"), ("SARIMA 22.0", "SARIMA (22,0)"), ("SARIMA + campanha 27.0", "(27,0)")]),
    ("N14", [], [("Logística média=0.810 desvio=0.030", "de 0,810"), ("antes de dividir: 0.83", "83%"), ("dentro da rodada: 0.51", "perto de 50%")]),
    ("N14", [("partes = 5", "partes = 10")], [("Logística média=0.812 desvio=0.041", "para 0,812")]),
    ("N14", [("minimo_na_folha = 1 ", "minimo_na_folha = 10 ")], [("12 0.93", "para em 0,93")]),
    ("N14", [("forca = 20", "forca = 40")], [("fluxo_dia 20.7 20.6 19.9 7.9", "sobra só o fluxo")]),
    ("N32", [], [("8 0.69 0.17", "0,69 no mês 8"), ("7 0.76 0.07", "0,07 no mês 7"), ("43%", "43% dos avisados"), ("17%", "são 17%"), ("42%", "mostram 42%"), ("0.78 | AUC do relatório: 0.72", "de 0,78 para 0,72")]),
    ("N32", [("meses_de_treino = [9, 10]", "meses_de_treino = list(range(1, 11))")], [("0.66", "a AUC é de 0,66"), ("0.63", "(0,63)")]),
]


def junta(t):
    return " ".join(t.split())


def quase(s, saida, margem=.1):
    """N10: o SARIMA para em pontos um pouco diferentes conforme o processador. Vale o mesmo texto, com números até 10% distantes."""
    num = r"-?\d+(?:\.\d+)?"
    alvo = [float(x) for x in re.findall(num, s)]
    achados = re.findall(re.sub(num, "§", re.escape(s).replace("\\-", "-").replace("\\.", ".")).replace("§", f"({num})"), saida)
    return any(all(abs(float(a) - b) <= margem * abs(b) for a, b in zip([m] if isinstance(m, str) else m, alvo)) for m in achados)


def rotulo(c):
    return c[0] + "".join(f"[{n.strip()}]" for _, n in c[1])


@pytest.mark.parametrize("cod,trocas,pares", [pytest.param(*c, id=rotulo(c)) for c in CASOS] + [pytest.param(*c, id=rotulo(c), marks=pytest.mark.lento) for c in LENTOS])
def test_saida_e_respostas(cod, trocas, pares):
    saida, texto = junta(executa(cod, trocas)[0]), respostas(cod)
    falhas = [f"não saiu: {s!r}" for s, _ in pares if junta(s) not in saida and not (cod == "N10" and quase(junta(s), saida))]
    falhas += [f"não está nas Respostas: {r!r}" for _, r in pares if junta(r).lower() not in texto.lower()]
    assert not falhas, "\n".join(falhas)


def test_todos_os_notebooks_tem_caso():
    from executor import RAIZ
    existem = {f.name.split("__")[1][:3] for f in (RAIZ / "fontes_notebooks").glob("*.py")}
    assert existem == {c[0] for c in CASOS + LENTOS}


@pytest.mark.parametrize("cod", sorted({c[0] for c in CASOS + LENTOS}))
def test_molde(cod):
    """Pergunta de negócio, pontos de edição e aplicação ao projeto, em todos."""
    t = "\n".join(c for _, c in celulas(cod))
    for parte in ["Altere aqui", "## Para o projeto", "Rede Aroeira"] if cod != "N04" else ["Altere aqui"]:
        assert parte in t, parte
