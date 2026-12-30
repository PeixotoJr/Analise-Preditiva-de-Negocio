for raio in [0.3, 0.6, 1.0, 1.4, 3.0]:
    g = DBSCAN(eps=raio, min_samples=5).fit_predict(xy)
    print(f"raio={raio}  grupos={len(set(g) - {-1})}  ruído={(g == -1).sum()}")
