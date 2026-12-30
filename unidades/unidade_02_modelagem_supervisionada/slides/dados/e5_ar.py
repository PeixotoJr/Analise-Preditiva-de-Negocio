arima = SARIMAX(log, order=(0, 1, 1)).fit(disp=False)     # sem a parte sazonal
sarima = ajustar(log)
for nome, m in {"ARIMA": arima, "SARIMA": sarima}.items():
    print(f"{nome:7s} MAE = {erros(teste, np.exp(m.forecast(12)))[0]:.1f}")
