colunas = ["divulgacao_mil", "fluxo_dia", "area_m2", "shopping"]
multipla = LinearRegression().fit(treino[colunas], treino["faturamento_mil"])
print("Intercepto:", multipla.intercept_.round(1))
for nome, valor in zip(colunas, multipla.coef_):
    print(f"{nome:15s} {valor:7.3f}")
