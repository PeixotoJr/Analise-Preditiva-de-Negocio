painel = pd.read_csv("previsto_realizado.csv", parse_dates=["mes"])
painel["erro_%"] = 100 * (painel["realizado_mil"] - painel["previsto_mil"]) / painel["realizado_mil"]
painel["mape_3m"] = painel["erro_%"].abs().rolling(3).mean()          # média móvel de 3 meses
print(painel.tail(5).round(1).to_string(index=False))
print("MAPE do ano:", painel["erro_%"].abs().mean().round(1), "%")
