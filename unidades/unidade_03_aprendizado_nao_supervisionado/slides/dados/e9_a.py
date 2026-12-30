import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler
base = pd.read_csv("clientes_rfv.csv")
colunas = ["recencia_dias", "compras_ano", "valor_ano"]
Z = StandardScaler().fit_transform(base[colunas])    # média 0 e desvio 1
N = MinMaxScaler().fit_transform(base[colunas])      # menor = 0 e maior = 1
print("C001 padronizado: ", Z[0].round(2))
print("C001 normalizado: ", N[0].round(2))
