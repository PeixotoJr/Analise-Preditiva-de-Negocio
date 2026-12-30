from prophet import Prophet
dados = serie.reset_index().rename(columns={"mes": "ds", "vendas_mil": "y"})  # nomes exigidos
def ajustar_prophet(d):
    m = Prophet(seasonality_mode="multiplicative", yearly_seasonality=True,
                weekly_seasonality=False, daily_seasonality=False)
    m.add_regressor("campanha")
    return m.fit(d)

prophet = ajustar_prophet(dados[:-12])
prev_prophet = prophet.predict(dados[-12:]).set_index("ds")["yhat"]
print(f"Prophet MAE={erros(teste, prev_prophet)[0]:.1f}  MAPE={erros(teste, prev_prophet)[2]:.1f}%")
