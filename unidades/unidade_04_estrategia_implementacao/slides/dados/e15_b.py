estoque = pd.read_csv("estoque_lojas.csv")
estoque["dias"] = estoque["estoque"] / estoque["venda_prevista_dia"]   # dias de cobertura
prazo = 5                                            # a reposição leva 5 dias
estoque["situacao"] = pd.cut(estoque["dias"], [0, prazo, 12, 99], labels=["REPOR JA", "ok", "sobra"])
print(estoque.sort_values("dias").round(1).to_string(index=False))
