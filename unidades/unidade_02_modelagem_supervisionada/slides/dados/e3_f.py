from sklearn.metrics import mean_absolute_error, root_mean_squared_error
extras = ["idade_gerente", "dist_praia_km", "vagas"]
modelos = {"A": ["divulgacao_mil"], "B": colunas, "C": colunas + extras}
for nome, x in modelos.items():
    m = LinearRegression().fit(treino[x], treino["faturamento_mil"])
    r2, n, k = m.score(treino[x], treino["faturamento_mil"]), len(treino), len(x)
    aj = 1 - (1 - r2) * (n - 1) / (n - k - 1)
    prev = m.predict(teste[x]); real = teste["faturamento_mil"]
    print(nome, f"R2={r2:.3f} ajustado={aj:.3f}",
          f"MAE={mean_absolute_error(real, prev):.1f} RMSE={root_mean_squared_error(real, prev):.1f}")
