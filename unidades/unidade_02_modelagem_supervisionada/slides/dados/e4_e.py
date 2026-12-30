from statsmodels.tsa.stattools import pacf
print("ACF  1 a 3:", acf(vendas, nlags=3)[1:].round(2))
print("PACF 1 a 3:", pacf(vendas, nlags=3, method="ywm")[1:].round(2))

# Para ver os gráficos:
# from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
# plot_acf(vendas, lags=24); plot_pacf(vendas, lags=24)
