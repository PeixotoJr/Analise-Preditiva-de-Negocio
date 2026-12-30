from statsmodels.tsa.statespace.sarimax import SARIMAX
def ajustar(y, ordem=(0, 1, 1), exog=None):
    modelo = SARIMAX(y, exog=exog, order=ordem, seasonal_order=(0, 1, 1, 12))
    return modelo.fit(disp=False, maxiter=200)

for ordem in [(0, 1, 1), (1, 1, 0), (1, 1, 1)]:
    print(ordem, "AIC =", round(ajustar(log, ordem).aic, 1))
