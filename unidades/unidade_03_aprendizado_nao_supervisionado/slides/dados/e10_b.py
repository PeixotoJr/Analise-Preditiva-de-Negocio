from sklearn.metrics import silhouette_samples
base["grupo"] = agrupar(4).labels_
base["silhueta"] = silhouette_samples(Z, base["grupo"])
print(base.groupby("grupo")["silhueta"].agg(["mean", "min", "size"]).round(2))
piores = base.nsmallest(3, "silhueta").round(2)
print(piores[["cliente"] + colunas + ["grupo", "silhueta"]].to_string(index=False))
