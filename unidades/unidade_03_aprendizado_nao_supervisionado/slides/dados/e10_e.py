lojas["grupo"] = fcluster(arvore, t=3, criterion="maxclust")   # corta em três grupos
perfil = lojas.groupby("grupo").mean().round(0).astype(int)
print(perfil.assign(lojas=lojas["grupo"].value_counts()).to_string())
