def erros(real, prev):
    e = real - prev
    return e.abs().mean(), (e**2).mean() ** 0.5, 100 * (e / real).abs().mean()

previsoes = {"Ingenua": ingenua, "Media movel (3)": media3, "Suav. simples": simples, "Holt": holt,
             "Ingenua sazonal": sazonal, "Holt-Winters": hw}
for nome, prev in previsoes.items():
    mae, rmse, mape = erros(teste, prev)
    print(f"{nome:16s} MAE={mae:6.1f}  RMSE={rmse:6.1f}  MAPE={mape:5.1f}%")
