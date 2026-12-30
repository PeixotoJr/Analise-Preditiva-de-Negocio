base = base.drop_duplicates()                        # tira linhas repetidas
base["tipo_ponto"] = base["tipo_ponto"].str.strip().str.lower()
erro = base["faturamento_mil"] > 1000                # um zero a mais na digitação
base.loc[erro, "faturamento_mil"] /= 10
print(base.shape, base["tipo_ponto"].unique().tolist(), "| corrigidos:", erro.sum())
