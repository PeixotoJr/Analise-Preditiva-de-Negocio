from statsmodels.stats.diagnostic import acorr_ljungbox
residuo = com.resid.iloc[13:]                        # os 13 primeiros só iniciam o modelo
print("Ljung-Box, valor p:", acorr_ljungbox(residuo, lags=[12])["lb_pvalue"].round(2).item())
