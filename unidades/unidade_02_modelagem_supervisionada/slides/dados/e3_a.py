import pandas as pd
base = pd.read_csv("lojas_bruta.csv")
print("Linhas e colunas:", base.shape)
print("Linhas repetidas:", base.duplicated().sum())
print("Fluxo ausente:", base["fluxo_dia"].isna().sum())
print(base["tipo_ponto"].value_counts().to_string())
print("Maiores vendas:", base["faturamento_mil"].nlargest(3).tolist())
