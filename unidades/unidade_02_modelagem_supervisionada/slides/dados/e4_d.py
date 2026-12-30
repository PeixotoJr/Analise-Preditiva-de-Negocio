from statsmodels.tsa.stattools import acf, adfuller
print("Autocorrelação, defasagens 1 e 12:", acf(vendas, nlags=12)[[1, 12]].round(2))
print("ADF, valor p na série original:", round(adfuller(vendas)[1], 3))
crescimento = (vendas / vendas.shift(12) - 1).dropna()  # variação sobre o mesmo mês do ano anterior
print("Crescimento médio em 12 meses:", round(100 * crescimento.mean(), 1), "%")
