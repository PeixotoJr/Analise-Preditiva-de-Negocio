import pandas as pd, numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
mun = pd.read_csv("municipios.csv").set_index("municipio")
Z = StandardScaler().fit_transform(mun)
pca = PCA(n_components=3).fit(Z)
cargas = pd.DataFrame(pca.components_.T, index=mun.columns, columns=["PC1", "PC2", "PC3"])
print(cargas.round(2))
