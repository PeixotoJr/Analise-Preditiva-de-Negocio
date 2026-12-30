from sklearn.cluster import KMeans
rfv = pd.read_csv("clientes_rfv.csv").set_index("cliente")
Zr = StandardScaler().fit_transform(rfv)
grupo = KMeans(4, n_init=10, random_state=42).fit_predict(Zr)
p2 = PCA(n_components=2).fit(Zr)
print(pd.DataFrame(p2.components_.T, index=rfv.columns, columns=["PC1", "PC2"]).round(2))
print("Os dois eixos guardam", round(100 * p2.explained_variance_ratio_.sum()), "% da variação")
