from statsmodels.tsa.seasonal import seasonal_decompose
partes = seasonal_decompose(vendas, model="multiplicative", period=12)
indices = partes.seasonal.iloc[:12].round(2)
print("Dezembro:", indices.iloc[11], "| Julho:", indices.iloc[6], "| Fevereiro:", indices.iloc[1])
