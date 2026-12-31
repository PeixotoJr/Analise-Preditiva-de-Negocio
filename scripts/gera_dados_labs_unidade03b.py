"""Dados prontos dos laboratórios H12 a H14: municípios, segmentos, vendas diárias, posição das fraudes em cada fila e cestas.
Executar na raiz, depois de gera_aula18.py e gera_bases_unidade03.py: python scripts/gera_dados_labs_unidade03b.py"""
import json, os
import numpy as np, pandas as pd
from sklearn.cluster import KMeans
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler
from sklearn.svm import OneClassSVM
os.makedirs("fontes_lab/dados", exist_ok=True)
def grava(nome, d): json.dump(d, open(f"fontes_lab/dados/{nome}.json", "w"), separators=(",", ":"), ensure_ascii=False)
lista = lambda v, c=2: [round(float(k), c) for k in v]

# H12: oito indicadores de 184 municípios fictícios e os quatro segmentos de clientes do encontro 9
m = pd.read_csv("datasets/municipios.csv"); rfv = pd.read_csv("datasets/clientes_rfv.csv").set_index("cliente")
g = KMeans(4, n_init=10, random_state=42).fit_predict(StandardScaler().fit_transform(rfv))
nome = {rfv[g == k].mean()["valor_ano"]: k for k in range(4)}; ordem = [nome[v] for v in sorted(nome, reverse=True)]    # do maior ao menor gasto
grava("municipios", {"id": m["municipio"].tolist(), "x": [lista(m[c], 1) for c in m.columns[1:]]})
grava("segmentos", {"x": [lista(rfv[c]) for c in rfv.columns], "g": "".join(str(ordem.index(k)) for k in g)})

# H13: um ano de vendas de uma loja e, para cada método, em que posição da fila de alertas aparece cada fraude
v = pd.read_csv("datasets/vendas_diarias.csv"); grava("diarias", {"v": lista(v["vendas_mil"], 1)})
t = pd.read_csv("datasets/transacoes.csv"); x = ["valor", "hora", "distancia_km", "compras_no_dia"]
def filas(t):
    Z = StandardScaler().fit_transform(t[x])
    notas = {"z": np.abs(Z).max(axis=1), "if": -IsolationForest(n_estimators=300, random_state=42).fit(t[x]).score_samples(t[x]),
             "lof": -LocalOutlierFactor(n_neighbors=50).fit(Z).negative_outlier_factor_, "svm": -OneClassSVM(nu=0.01, gamma=0.1).fit(Z).score_samples(Z)}
    d = {"n": len(t), "f": int(t["fraude"].sum())}
    for n, s in notas.items():
        fila = np.argsort(-s, kind="stable"); d[n] = [int(p) + 1 for p in np.flatnonzero(t["fraude"].values[fila])]
    return d
noite = t["hora"] < 6
F = {"todas": filas(t), "dia": filas(t[~noite].reset_index(drop=True)), "noite": [int(noite.sum()), int(t.loc[noite, "fraude"].sum())]}
grava("alertas", F)

# H14: cada cesta vira um número; o bit i diz se o item i está nela
c = pd.read_csv("datasets/cestas.csv"); itens = c["item"].value_counts().index.tolist()
b = c.assign(b=c["item"].map({k: 2 ** i for i, k in enumerate(itens)})).groupby("cesta")["b"].sum()
grava("cestas", {"itens": itens, "c": [int(k) for k in b]})
print("dados dos laboratórios H12 a H14 gravados")
if __name__ == "__main__":
    for b_ in ("todas", "dia"): print(b_, F[b_]["n"], F[b_]["f"], {n: [sum(p <= k for p in F[b_][n]) for k in (20, 40, 100, 200)] for n in ("z", "if", "lof", "svm")})
    print(F["noite"], itens)
