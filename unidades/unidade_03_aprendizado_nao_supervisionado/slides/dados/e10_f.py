for metodo in ["single", "complete", "average", "ward"]:
    g = fcluster(linkage(ZL, metodo), t=3, criterion="maxclust")
    print(f"{metodo:9s} lojas por grupo: {np.sort(np.bincount(g)[1:])}")

for metodo in ["single", "ward"]:                     # agora com os 300 clientes
    g = fcluster(linkage(Z, metodo), t=4, criterion="maxclust")
    print(f"{metodo:9s} clientes por grupo: {np.sort(np.bincount(g)[1:])}")
