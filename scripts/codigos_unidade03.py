# Códigos dos slides da Unidade III (encontros 9 a 13). Cada célula "# %%" vira dois arquivos em slides/dados:
# o código (.py) e a saída real (.txt). Execute com scripts/executa_codigos.py.

# %% e9_a
import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler
base = pd.read_csv("clientes_rfv.csv")
colunas = ["recencia_dias", "compras_ano", "valor_ano"]
Z = StandardScaler().fit_transform(base[colunas])    # média 0 e desvio 1
N = MinMaxScaler().fit_transform(base[colunas])      # menor = 0 e maior = 1
print("C001 padronizado: ", Z[0].round(2))
print("C001 normalizado: ", N[0].round(2))

# %% e9_b
from sklearn.metrics.pairwise import cosine_similarity, euclidean_distances
empregos = {"agro": [10, 100, 45, 20], "industria": [5, 50, 30, 15], "servicos": [15, 150, 25, 85]}
cidades = pd.DataFrame(empregos, index=["Serra", "Vale", "Sertão", "Praia"])   # em centenas
print("Distância euclidiana\n", euclidean_distances(cidades).round(0))
print("Similaridade do cosseno\n", cosine_similarity(cidades).round(2))

# %% e9_c
from sklearn.cluster import KMeans
modelo = KMeans(n_clusters=4, n_init=10, random_state=42)   # 4 grupos, 10 inícios
base["grupo"] = modelo.fit_predict(Z)                       # usa os dados padronizados
print(base.groupby("grupo")[colunas].mean().round(1).assign(clientes=base["grupo"].value_counts()))

# %% e10_a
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

# %% e10_b
from sklearn.metrics import silhouette_samples
base["grupo"] = agrupar(4).labels_
base["silhueta"] = silhouette_samples(Z, base["grupo"])
print(base.groupby("grupo")["silhueta"].agg(["mean", "min", "size"]).round(2))
piores = base.nsmallest(3, "silhueta").round(2)
print(piores[["cliente"] + colunas + ["grupo", "silhueta"]].to_string(index=False))

# %% e10_c
from sklearn.metrics import adjusted_rand_score
sorteio = np.random.default_rng(42)
for k in [3, 4, 5, 6]:
    original, notas = agrupar(k).labels_, []
    for i in range(30):                                  # 30 amostras com 80% dos clientes
        parte = sorteio.choice(len(Z), 240, replace=False)
        novo = agrupar(k, Z[parte], semente=i).labels_
        notas.append(adjusted_rand_score(original[parte], novo))
    print(f"K={k}  concordância média={np.mean(notas):.2f}  pior caso={min(notas):.2f}")

# %% e10_d
from scipy.cluster.hierarchy import linkage, fcluster, dendrogram
lojas = pd.read_csv("lojas_perfil.csv").set_index("loja")
ZL = StandardScaler().fit_transform(lojas)
arvore = linkage(ZL, method="ward")                  # une os grupos mais próximos, passo a passo
print("Alturas das cinco uniões finais:", arvore[-5:, 2].round(1))
# dendrogram(arvore, labels=lojas.index)             # desenha a árvore

# %% e10_e
lojas["grupo"] = fcluster(arvore, t=3, criterion="maxclust")   # corta em três grupos
perfil = lojas.groupby("grupo").mean().round(0).astype(int)
print(perfil.assign(lojas=lojas["grupo"].value_counts()).to_string())

# %% e10_f
for metodo in ["single", "complete", "average", "ward"]:
    g = fcluster(linkage(ZL, metodo), t=3, criterion="maxclust")
    print(f"{metodo:9s} lojas por grupo: {np.sort(np.bincount(g)[1:])}")

for metodo in ["single", "ward"]:                     # agora com os 300 clientes
    g = fcluster(linkage(Z, metodo), t=4, criterion="maxclust")
    print(f"{metodo:9s} clientes por grupo: {np.sort(np.bincount(g)[1:])}")

# %% e11_a
import pandas as pd, numpy as np
from sklearn.cluster import DBSCAN, KMeans
entregas = pd.read_csv("entregas.csv")
xy = entregas[["leste_km", "norte_km"]]              # as duas em km: não precisa padronizar
modelo = DBSCAN(eps=1.0, min_samples=5).fit(xy)
print(pd.Series(modelo.labels_).value_counts().sort_index().to_string())   # -1 = ruído

# %% e11_b
for raio in [0.3, 0.6, 1.0, 1.4, 3.0]:
    g = DBSCAN(eps=raio, min_samples=5).fit_predict(xy)
    print(f"raio={raio}  grupos={len(set(g) - {-1})}  ruído={(g == -1).sum()}")

# %% e11_c
from sklearn.cluster import HDBSCAN
g = HDBSCAN(min_cluster_size=20, copy=True).fit_predict(xy)
print(pd.Series(g).value_counts().sort_index().to_string())

# %% e11_c2
from sklearn.metrics import pairwise_distances
grupo = modelo.labels_
for k in range(3):
    pts = xy[grupo == k]
    d = pairwise_distances(pts)
    central = pts.iloc[d.mean(axis=0).argmin()]      # a entrega mais central do grupo (medoide)
    media = np.sqrt(((pts - pts.mean()) ** 2).sum(axis=1)).min()
    print(f"grupo {k}: ponto central {central.tolist()}, distância típica {d.mean(axis=0).min():.1f} km,",
          f"média a {media:.1f} km do cliente mais próximo")

# %% e11_d
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
mun = pd.read_csv("municipios.csv").set_index("municipio")
Z = StandardScaler().fit_transform(mun)              # oito indicadores na mesma escala
pca = PCA().fit(Z)
print("Variância explicada (%):", (100 * pca.explained_variance_ratio_).round(0))
print("Acumulada (%):          ", (100 * pca.explained_variance_ratio_.cumsum()).round(0))
sem_escala = PCA().fit(mun)
print("Sem padronizar, o primeiro explica", round(100 * sem_escala.explained_variance_ratio_[0], 1), "%")

# %% e12_a
import pandas as pd, numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
mun = pd.read_csv("municipios.csv").set_index("municipio")
Z = StandardScaler().fit_transform(mun)
pca = PCA(n_components=3).fit(Z)
cargas = pd.DataFrame(pca.components_.T, index=mun.columns, columns=["PC1", "PC2", "PC3"])
print(cargas.round(2))

# %% e12_b
notas = pd.DataFrame(pca.transform(Z), index=mun.index, columns=["PC1", "PC2", "PC3"])
print(notas.nlargest(3, "PC1").round(1).to_string())
print(notas.nsmallest(3, "PC1").round(1).to_string())

# %% e12_c
from sklearn.cluster import KMeans
rfv = pd.read_csv("clientes_rfv.csv").set_index("cliente")
Zr = StandardScaler().fit_transform(rfv)
grupo = KMeans(4, n_init=10, random_state=42).fit_predict(Zr)
p2 = PCA(n_components=2).fit(Zr)
print(pd.DataFrame(p2.components_.T, index=rfv.columns, columns=["PC1", "PC2"]).round(2))
print("Os dois eixos guardam", round(100 * p2.explained_variance_ratio_.sum()), "% da variação")

# %% e12_d
x = np.array([10, 12, 11, 13, 12, 40])
z = (x - x.mean()) / x.std(ddof=1)
q1, q3 = np.percentile(x, [25, 75])
print("Z do 40:", z[-1].round(2), "| limite do IQR:", q3 + 1.5 * (q3 - q1))

# %% e12_e
dia = pd.read_csv("vendas_diarias.csv", parse_dates=["data"]).set_index("data")
v = dia["vendas_mil"]
z = (v - v.mean()) / v.std()
q1, q3 = v.quantile([.25, .75])
fora = (v < q1 - 1.5 * (q3 - q1)) | (v > q3 + 1.5 * (q3 - q1))
print("Z-score:", (z.abs() > 3).sum(), "dia(s) |", [f"{d:%d/%m}" for d in v[z.abs() > 3].index])
print("IQR:    ", fora.sum(), "dia(s) |", [f"{d:%d/%m}" for d in v[fora].index])

# %% e12_f
semana = v.groupby(v.index.dayofweek)                # compara cada dia com os iguais a ele
mediana = semana.transform("median")
mad = (v - mediana).abs().groupby(v.index.dayofweek).transform("median")
z_rob = 0.6745 * (v - mediana) / mad
nomes = "seg ter qua qui sex sáb dom".split()
for d, valor in v[z_rob.abs() > 5].items():
    print(f"{d:%d/%m} {nomes[d.dayofweek]}  vendeu {valor:5.1f}  normal {mediana[d]:.1f}")

# %% e13_a
import pandas as pd, numpy as np
from sklearn.ensemble import IsolationForest
t = pd.read_csv("transacoes.csv")
x = ["valor", "hora", "distancia_km", "compras_no_dia"]
floresta = IsolationForest(n_estimators=300, random_state=42).fit(t[x])
t["suspeita"] = -floresta.score_samples(t[x])        # maior = mais estranha
print(t.nlargest(4, "suspeita")[["compra"] + x + ["suspeita"]].round(2).to_string(index=False))

# %% e13_b
from sklearn.neighbors import LocalOutlierFactor
from sklearn.svm import OneClassSVM
from sklearn.preprocessing import StandardScaler
Z = StandardScaler().fit_transform(t[x])
notas = {"Z-score (maior |z|)": np.abs(Z).max(axis=1),
         "Isolation Forest": t["suspeita"].values,
         "LOF": -LocalOutlierFactor(n_neighbors=50).fit(Z).negative_outlier_factor_,
         "One-Class SVM": -OneClassSVM(nu=0.01, gamma=0.1).fit(Z).score_samples(Z)}
for nome, nota in notas.items():
    fila = np.argsort(-nota)[:40]                    # a equipe analisa 40 por dia
    print(f"{nome:20s} fraudes entre os 40 alertas: {t['fraude'].values[fila].sum()}")

# %% e13_c
for n in [20, 40, 100, 200]:
    fila = t.nlargest(n, "suspeita")
    achou = fila["fraude"].sum()
    recall = achou / t["fraude"].sum()
    print(f"{n:3d} alertas ({n / len(t):.1%})  fraudes={achou}  precisão={achou / n:.0%}  recall={recall:.0%}")

# %% e13_c2
candidatas = t.nlargest(100, "suspeita")             # 1. as 100 mais estranhas
por_nota = candidatas.head(40)                       # 2a. as 40 de maior nota
por_valor = candidatas.nlargest(40, "valor")         # 2b. as 40 de maior valor em risco
for nome, fila in {"Pela nota": por_nota, "Pelo valor": por_valor}.items():
    f = fila[fila["fraude"] == 1]
    print(f"{nome:10s} fraudes={len(f)}  dinheiro protegido=R$ {f['valor'].sum():.0f}")

# %% e13_d
import warnings; warnings.filterwarnings("ignore")
from mlxtend.frequent_patterns import apriori, association_rules
linhas = pd.read_csv("cestas.csv")
cestas = pd.crosstab(linhas["cesta"], linhas["item"]).astype(bool)   # uma coluna por item
frequentes = apriori(cestas, min_support=0.05, use_colnames=True)
print(cestas.shape, "|", len(frequentes), "conjuntos frequentes")

# %% e13_e
regras = association_rules(frequentes, metric="confidence", min_threshold=0.4)
simples = (regras["antecedents"].str.len() == 1) & (regras["consequents"].str.len() == 1)
um = regras[simples].copy()                          # só regras do tipo "um item -> um item"
um["regra"] = [f"{min(a)} -> {min(b)}" for a, b in zip(um["antecedents"], um["consequents"])]
cols = ["regra", "support", "confidence", "lift"]
fortes = um[cols].round(2).sort_values(["lift", "regra"], ascending=[False, True])
print(fortes.head(9).to_string(index=False))

# %% e13_f
print("Leite aparece em", f"{cestas['leite'].mean():.0%}", "das cestas")
com_leite = um[um["regra"].str.endswith("leite")].sort_values("confidence", ascending=False)
print(com_leite[cols].head(4).round(2).to_string(index=False))
