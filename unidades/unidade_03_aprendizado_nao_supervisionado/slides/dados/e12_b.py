notas = pd.DataFrame(pca.transform(Z), index=mun.index, columns=["PC1", "PC2", "PC3"])
print(notas.nlargest(3, "PC1").round(1).to_string())
print(notas.nsmallest(3, "PC1").round(1).to_string())
