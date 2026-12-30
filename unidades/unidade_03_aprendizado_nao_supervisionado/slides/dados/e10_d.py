from scipy.cluster.hierarchy import linkage, fcluster, dendrogram
lojas = pd.read_csv("lojas_perfil.csv").set_index("loja")
ZL = StandardScaler().fit_transform(lojas)
arvore = linkage(ZL, method="ward")                  # une os grupos mais próximos, passo a passo
print("Alturas das cinco uniões finais:", arvore[-5:, 2].round(1))
# dendrogram(arvore, labels=lojas.index)             # desenha a árvore
