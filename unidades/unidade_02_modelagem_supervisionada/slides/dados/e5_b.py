from statsmodels.tsa.holtwinters import ExponentialSmoothing, SimpleExpSmoothing
op = {"initialization_method": "estimated"}
simples = SimpleExpSmoothing(treino, **op).fit().forecast(12)
holt = ExponentialSmoothing(treino, trend="add", **op).fit().forecast(12)
op_hw = {"trend": "add", "seasonal": "mul", "seasonal_periods": 12, **op}
modelo_hw = ExponentialSmoothing(treino, **op_hw).fit()
hw = modelo_hw.forecast(12)
