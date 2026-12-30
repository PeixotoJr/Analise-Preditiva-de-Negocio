import pandas as pd
serie = pd.read_csv("vendas_mensais.csv", index_col="mes", parse_dates=True).asfreq("MS")
vendas = serie["vendas_mil"]
treino, teste = vendas[:-12], vendas[-12:]           # os 12 meses mais recentes ficam fora

ingenua = pd.Series(treino.iloc[-1], index=teste.index)          # repete o último mês
sazonal = pd.Series(treino.iloc[-12:].values, index=teste.index) # repete o ano anterior
media3 = pd.Series(treino.iloc[-3:].mean(), index=teste.index)   # média dos 3 últimos
