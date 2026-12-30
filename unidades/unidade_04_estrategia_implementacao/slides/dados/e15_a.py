import pandas as pd
import matplotlib.pyplot as plt
clube = pd.read_csv("cancelamento.csv")
sinais = {"Mais de 45 dias sem comprar": clube["dias_sem_comprar"] > 45,
          "Duas ou mais reclamações": clube["reclamacoes"] >= 2,
          "Menos de um ano de clube": clube["meses_clube"] < 12, "Média do clube": clube["cancelou"] >= 0}
imp = pd.Series({nome: 100 * clube.loc[s, "cancelou"].mean() for nome, s in sinais.items()}).sort_values()
cores = ["#B0B7C3"] * 2 + ["#D96C00"] * 2            # cor forte só para o que importa
fig, eixo = plt.subplots(figsize=(7, 2.6))
eixo.barh(imp.index, imp, color=cores)
for i, v in enumerate(imp): eixo.text(v + 0.4, i, f"{v:.0f}%", va="center")
eixo.set_title("Quem reclama ou some cancela muito mais que a média", loc="left", weight="bold")
eixo.set_xticks([]); eixo.spines[:].set_visible(False)
fig.tight_layout(); fig.savefig("grafico_sinais.pdf")
print(imp.round(1).to_dict())
