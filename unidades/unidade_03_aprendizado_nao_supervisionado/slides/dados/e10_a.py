import pandas as pd, numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
base = pd.read_csv("clientes_rfv.csv")
colunas = ["recencia_dias", "compras_ano", "valor_ano"]
Z = StandardScaler().fit_transform(base[colunas])
def agrupar(k, dados=Z, semente=42):
    return KMeans(k, n_init=10, random_state=semente).fit(dados)

for k in range(2, 8):
    m = agrupar(k)
    print(f"K={k}  inércia={m.inertia_:5.0f}  silhueta={silhouette_score(Z, m.labels_):.2f}")
