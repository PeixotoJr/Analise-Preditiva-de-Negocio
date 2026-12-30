from statsmodels.tsa.stattools import acf, pacf
log = np.log(treino)                                 # o log estabiliza a sazonalidade
z = log.diff().diff(12).dropna()                     # tira a tendência e a sazonalidade
print("Sobraram", len(z), "meses. Faixa do acaso: +/-", round(2 / len(z) ** 0.5, 2))
print("ACF  nas defasagens 1, 2 e 12:", acf(z, nlags=12)[[1, 2, 12]].round(2))
print("PACF nas defasagens 1, 2 e 12:", pacf(z, nlags=12, method="ywm")[[1, 2, 12]].round(2))
