import pandas as pd, numpy as np
from sklearn.cluster import DBSCAN, KMeans
entregas = pd.read_csv("entregas.csv")
xy = entregas[["leste_km", "norte_km"]]              # as duas em km: não precisa padronizar
modelo = DBSCAN(eps=1.0, min_samples=5).fit(xy)
print(pd.Series(modelo.labels_).value_counts().sort_index().to_string())   # -1 = ruído
