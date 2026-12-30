novos = pd.read_csv("clientes_mes.csv")              # chegou do sistema neste mês
limites = {"meses_clube": (0, 120), "compras_mes": (0, 60), "dias_sem_comprar": (0, 365),
           "reclamacoes": (0, 50), "usa_app": (0, 1), "cupons_mes": (0, 60)}
ruins = pd.Series(False, index=novos.index)
for coluna, (menor, maior) in limites.items():
    problema = ~novos[coluna].between(menor, maior)  # pega também os ausentes
    ruins |= problema
    if problema.any(): print(coluna, "->", problema.sum(), "linha(s) com problema")
print(f"{ruins.sum()} de {len(novos)} clientes vão para conferência")
