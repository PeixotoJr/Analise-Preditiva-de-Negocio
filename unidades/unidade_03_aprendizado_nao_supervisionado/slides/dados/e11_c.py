from sklearn.cluster import HDBSCAN
g = HDBSCAN(min_cluster_size=20, copy=True).fit_predict(xy)
print(pd.Series(g).value_counts().sort_index().to_string())
