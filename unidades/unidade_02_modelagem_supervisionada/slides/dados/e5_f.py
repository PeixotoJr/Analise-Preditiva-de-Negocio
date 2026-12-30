camp = serie["campanha"]                             # campanhas planejadas: conhecidas antes
sem = ajustar(log)
com = ajustar(log, exog=camp[:-12])
prev_sem = np.exp(sem.forecast(12))                  # desfaz o log
prev_com = np.exp(com.forecast(12, exog=camp[-12:]))
print("Efeito da campanha:", round(100 * (np.exp(com.params["campanha"]) - 1), 1), "%")
for nome, p in {"SARIMA": prev_sem, "SARIMA + campanha": prev_com}.items():
    print(f"{nome:18s} MAE={erros(teste, p)[0]:.1f}  MAPE={erros(teste, p)[2]:.1f}%")
