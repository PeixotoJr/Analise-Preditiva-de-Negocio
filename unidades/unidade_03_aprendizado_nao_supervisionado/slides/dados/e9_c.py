from sklearn.cluster import KMeans
modelo = KMeans(n_clusters=4, n_init=10, random_state=42)   # 4 grupos, 10 inícios
base["grupo"] = modelo.fit_predict(Z)                       # usa os dados padronizados
print(base.groupby("grupo")[colunas].mean().round(1).assign(clientes=base["grupo"].value_counts()))
