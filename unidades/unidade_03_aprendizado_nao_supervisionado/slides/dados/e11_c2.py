from sklearn.metrics import pairwise_distances
grupo = modelo.labels_
for k in range(3):
    pts = xy[grupo == k]
    d = pairwise_distances(pts)
    central = pts.iloc[d.mean(axis=0).argmin()]      # a entrega mais central do grupo (medoide)
    media = np.sqrt(((pts - pts.mean()) ** 2).sum(axis=1)).min()
    print(f"grupo {k}: ponto central {central.tolist()}, distância típica {d.mean(axis=0).min():.1f} km,",
          f"média a {media:.1f} km do cliente mais próximo")
