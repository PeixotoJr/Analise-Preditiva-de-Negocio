from sklearn.metrics.pairwise import cosine_similarity, euclidean_distances
empregos = {"agro": [10, 100, 45, 20], "industria": [5, 50, 30, 15], "servicos": [15, 150, 25, 85]}
cidades = pd.DataFrame(empregos, index=["Serra", "Vale", "Sertão", "Praia"])   # em centenas
print("Distância euclidiana\n", euclidean_distances(cidades).round(0))
print("Similaridade do cosseno\n", cosine_similarity(cidades).round(2))
