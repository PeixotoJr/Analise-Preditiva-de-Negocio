from sklearn.linear_model import LinearRegression
reta = LinearRegression().fit(treino[["divulgacao_mil"]], treino["faturamento_mil"])
print("Intercepto:", reta.intercept_.round(1))
print("Inclinação:", reta.coef_[0].round(2))
print("R2 no treino:", round(reta.score(treino[["divulgacao_mil"]], treino["faturamento_mil"]), 3))
