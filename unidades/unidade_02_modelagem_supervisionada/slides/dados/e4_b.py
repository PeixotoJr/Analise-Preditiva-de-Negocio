serie = pd.read_csv("vendas_mensais.csv", index_col="mes", parse_dates=True)
vendas = serie["vendas_mil"].asfreq("MS")            # MS: início de cada mês
print(len(vendas), "meses, lacunas:", vendas.isna().sum())
print(vendas.head(3).to_string())
