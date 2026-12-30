from sklearn.neighbors import NearestNeighbors
rfv = pd.read_csv("clientes_rfv.csv").set_index("cliente")
z = (rfv - rfv.mean()) / rfv.std()                    # mesma escala para as três variáveis
melhor_cliente = rfv["valor_ano"].idxmax()
dist, pos = NearestNeighbors(n_neighbors=4).fit(z.values).kneighbors(z.loc[[melhor_cliente]].values)
print(rfv.iloc[pos[0]].assign(distancia=dist[0].round(2)).to_string())
