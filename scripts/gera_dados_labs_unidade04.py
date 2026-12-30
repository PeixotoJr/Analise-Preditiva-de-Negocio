"""Dados prontos dos laboratórios H15 e H16: o ano de uso do modelo do clube, o crédito em duas regiões e a pesquisa sem nome.
Executar na raiz, depois de gera_bases_unidade04.py: python scripts/gera_dados_labs_unidade04.py"""
import itertools
import json
import os

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

os.makedirs("fontes_lab/dados", exist_ok=True)


def grava(nome, d):
    with open(f"fontes_lab/dados/{nome}.json", "w", encoding="utf-8") as f:
        json.dump(d, f, separators=(",", ":"), ensure_ascii=False)


def lista(v, c=5):
    return [round(float(k), c) for k in v]


def logistica(X, y):
    return make_pipeline(StandardScaler(), LogisticRegression()).fit(X, y)


# H15: AUC, cancelamentos e fatias de cada variável, mês a mês, e um desafiante para cada período de treino
clube, uso = pd.read_csv("datasets/cancelamento.csv"), pd.read_csv("datasets/clube_em_uso.csv")
x = ["meses_clube", "compras_mes", "dias_sem_comprar", "reclamacoes", "usa_app", "cupons_mes"]
modelo = logistica(clube[x], clube["cancelou"])


def auc(m, d):
    return round(float(roc_auc_score(d["cancelou"], m.predict_proba(d[x])[:, 1])), 5)


fatias = {}
for v in x:
    cortes = np.unique(np.quantile(clube[v], [.2, .4, .6, .8]))
    conta = [np.bincount(np.searchsorted(cortes, d[v]), minlength=len(cortes) + 1).tolist() for d in [clube] + [d for _, d in uso.groupby("mes")]]
    fatias[v] = {"cortes": lista(cortes, 2), "n": conta}         # a primeira linha é o treino
prova = uso[uso["mes"] >= 11]
duelo = {}
for a, b in itertools.combinations_with_replacement(range(1, 11), 2):
    t = uso[uso["mes"].between(a, b)]
    m = logistica(t[x], t["cancelou"])
    duelo[f"{a}-{b}"] = [auc(m, prova), auc(m, t)]
grava("vigia", {"auc": [auc(modelo, d) for _, d in uso.groupby("mes")], "prova": auc(modelo, prova), "fatias": fatias, "duelo": duelo,
                "saiu": [[int(d["cancelou"][d["usa_app"] == k].sum()) for k in (0, 1)] + [int((d["usa_app"] == k).sum()) for k in (0, 1)] for _, d in uso.groupby("mes")]})

# H16: os pedidos do teste e um modelo para cada combinação de variáveis. O peso já está na unidade original
cred = pd.read_csv("datasets/credito_regioes.csv")
treino, teste = train_test_split(cred, test_size=0.4, random_state=42, stratify=cred["regiao"])
c = ["renda", "atraso_dias", "meses_emprego", "distancia_centro_km"]
modelos = {}
for k in range(1, 5):
    for q in itertools.combinations(range(4), k):
        m = logistica(treino[[c[i] for i in q]], treino["marcado_inadimplente"])
        modelos["".join(map(str, q))] = {"b0": round(float(m[1].intercept_[0]), 7), "b": [float(f"{w:.8g}") for w in m[1].coef_[0] / m[0].scale_], "m": lista(m[0].mean_, 5)}
pessoas = pd.read_csv("datasets/pesquisa_sem_nome.csv")
grava("justica", {"r": "".join(teste["regiao"]), "bom": "".join(map(str, teste["pagou_de_fato"])), "x": [lista(teste[k], 1) for k in c], "modelos": modelos,
                  "pessoas": {"bairro": [int(b[-2:]) for b in pessoas["bairro"]], "sexo": "".join(pessoas["sexo"]), "idade": pessoas["idade"].tolist()}})
print("dados dos laboratórios H15 e H16 gravados")
