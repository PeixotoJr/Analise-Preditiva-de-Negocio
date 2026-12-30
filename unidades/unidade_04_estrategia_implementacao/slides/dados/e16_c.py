pacote = joblib.load("modelo_clube.joblib")          # só abra arquivos de origem confiável
bons = novos[~ruins].copy()
bons["risco"] = pacote["modelo"].predict_proba(bons[pacote["colunas"]])[:, 1]
lista = bons[bons["risco"] >= pacote["limiar"]].sort_values("risco", ascending=False)
lista.to_excel("lista_do_mes.xlsx", index=False)     # planilha para a equipe de relacionamento
print(len(lista), "clientes na lista")
print(lista[["cliente", "dias_sem_comprar", "reclamacoes", "risco"]].head(4).round(2))
