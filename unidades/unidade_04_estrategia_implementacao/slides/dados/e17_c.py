cliente = pd.DataFrame([{"renda": 1900, "atraso_dias": 21, "meses_emprego": 8}])
z = m2[0].transform(cliente)[0]                      # cliente na escala do modelo
peso = pd.Series(m2[1].coef_[0] * z, index=x2)       # pontos que cada variável soma ou tira
print("Risco:", round(m2.predict_proba(cliente)[0, 1], 2))
print(peso.sort_values(ascending=False).round(2).to_string())
