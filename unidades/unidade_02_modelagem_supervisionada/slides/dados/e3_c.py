from sklearn.model_selection import train_test_split
base["shopping"] = (base["tipo_ponto"] == "shopping").astype(int)
treino, teste = train_test_split(base, test_size=0.3, random_state=42)

mediana = treino["fluxo_dia"].median()               # calculada só no treino
treino = treino.fillna({"fluxo_dia": mediana})
teste = teste.fillna({"fluxo_dia": mediana})
print(len(treino), len(teste), mediana)
