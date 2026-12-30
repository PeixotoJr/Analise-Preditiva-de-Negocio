"""Dados prontos dos laboratórios H09 a H11: clientes, lojas e entregas das bases sintéticas, com os grupos do K-Means dos encontros 9 e 10.
Executar na raiz, depois de gera_aula18.py e gera_bases_unidade03.py: python scripts/gera_dados_labs_unidade03.py"""
import json, os
import numpy as np, pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_samples
from sklearn.preprocessing import StandardScaler
os.makedirs("fontes_lab/dados", exist_ok=True)
def grava(nome, d): json.dump(d, open(f"fontes_lab/dados/{nome}.json", "w"), separators=(",", ":"), ensure_ascii=False)
lista = lambda v, c=3: [round(float(k), c) for k in v]
rfv = pd.read_csv("datasets/clientes_rfv.csv"); col = ["recencia_dias", "compras_ano", "valor_ano"]
clientes = {"id": rfv["cliente"].tolist(), "r": [int(v) for v in rfv[col[0]]], "f": [int(v) for v in rfv[col[1]]], "v": lista(rfv[col[2]], 2)}
grava("clientes", clientes)

# K-Means de K = 1 a 8 em três bases: padronizada, sem padronizar e pontos sorteados ao acaso (sem grupo algum)
def caminho(X):
    s = []
    for k in range(1, 9):
        m = KMeans(k, n_init=10, random_state=42).fit(X)
        q = silhouette_samples(X, m.labels_) if k > 1 else np.zeros(len(X))
        s.append({"k": k, "j": round(float(m.inertia_), 1), "g": "".join(map(str, m.labels_)), "s": lista(q, 2), "m": round(float(q.mean()), 5)})
    return s
Z = StandardScaler().fit_transform(rfv[col]); acaso = np.random.default_rng(2).uniform(0, 1, (300, 2))
grava("kmeans", {"z": caminho(Z), "bruto": caminho(rfv[col].values), "acaso": caminho(acaso), "xa": lista(acaso[:, 0]), "ya": lista(acaso[:, 1])})

lojas = pd.read_csv("datasets/lojas_perfil.csv"); e = pd.read_csv("datasets/entregas.csv")
grava("perfil", {"id": lojas["loja"].tolist(), "col": lojas.columns[1:].tolist(), "x": [lista(lojas[c], 1) for c in lojas.columns[1:]]})
grava("entregas", {"x": lista(e["leste_km"], 2), "y": lista(e["norte_km"], 2)})
print("dados dos laboratórios H09 a H11 gravados")
if __name__ == "__main__":
    for n, X in (("z", Z), ("acaso", acaso)): print(n, [(q["k"], q["j"], q["m"]) for q in caminho(X)])
