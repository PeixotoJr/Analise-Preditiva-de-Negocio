def testar(prever, inicio=48):                       # janela expansível, 1 mês à frente
    e = [abs(vendas.iloc[i] - prever(i)) for i in range(inicio, len(vendas))]
    return f"{len(e)} previsões, MAE = {np.mean(e):.1f}"
def f_hw(i):
    return ExponentialSmoothing(vendas[:i], **op_hw).fit().forecast(1).iloc[0]
def f_sarima(i):
    m = ajustar(np.log(vendas[:i]), exog=camp[:i])
    return np.exp(m.forecast(1, exog=camp[i:i + 1]).iloc[0])
def f_prophet(i):
    return ajustar_prophet(dados[:i]).predict(dados[i:i + 1])["yhat"].iloc[0]

metodos = {"Ingenua sazonal": lambda i: vendas.iloc[i - 12], "Holt-Winters": f_hw,
           "Prophet + campanha": f_prophet, "SARIMA + campanha": f_sarima}
for nome, f in metodos.items():
    print(f"{nome:18s}", testar(f))
