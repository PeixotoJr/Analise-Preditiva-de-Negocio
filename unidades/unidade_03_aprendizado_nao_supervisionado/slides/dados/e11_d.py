from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
mun = pd.read_csv("municipios.csv").set_index("municipio")
Z = StandardScaler().fit_transform(mun)              # oito indicadores na mesma escala
pca = PCA().fit(Z)
print("Variância explicada (%):", (100 * pca.explained_variance_ratio_).round(0))
print("Acumulada (%):          ", (100 * pca.explained_variance_ratio_.cumsum()).round(0))
sem_escala = PCA().fit(mun)
print("Sem padronizar, o primeiro explica", round(100 * sem_escala.explained_variance_ratio_[0], 1), "%")
