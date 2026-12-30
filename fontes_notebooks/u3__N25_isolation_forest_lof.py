# %% [markdown]
# # N25 – Isolation Forest, LOF e One-Class SVM
# **Análise Preditiva de Negócios · Aula 25 · em duplas**
#
# **Pergunta de negócio:** de 10.000 compras no cartão, quais 40 a equipe antifraude deve olhar hoje?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivo: `transacoes.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. As compras do dia
# A coluna `fraude` só foi preenchida depois da investigação. **Ela não entra nos modelos**: serve apenas para conferir.

# %%
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

arquivo = "transacoes.csv"
if not os.path.exists(arquivo):          # no Colab, pede o arquivo da base
    from google.colab import files
    files.upload()

t = pd.read_csv(arquivo)
x = ["valor", "hora", "distancia_km", "compras_no_dia"]
print(len(t), "compras,", t["fraude"].sum(), "fraudes confirmadas depois")
normais, fraudes = t[t["fraude"] == 0].sample(1500, random_state=1), t[t["fraude"] == 1]
plt.scatter(normais["hora"], normais["valor"], s=8, alpha=0.4, label="Normais (amostra)")
plt.scatter(fraudes["hora"], fraudes["valor"], s=28, marker="x", color="red", label="Fraudes")
plt.xlabel("Hora"); plt.ylabel("Valor (R$)"); plt.legend(); plt.show()

# %% [markdown]
# ## Nível 2 – Modificar
# ### 2. Quatro métodos, uma fila cada
# Execute com todas as compras. Depois ligue `sem_madrugada`: a regra simples cuida das compras antes das 6h, e os métodos ficam com o resto.

# %%
sem_madrugada = False                                # Altere aqui: agora True
alertas = 40                                         # Altere aqui: quantas compras a equipe analisa por dia

from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler
from sklearn.svm import OneClassSVM
noite = t["hora"] < 6
print("Antes das 6h:", noite.sum(), "compras,", t.loc[noite, "fraude"].sum(), "fraudes")
base = (t[~noite] if sem_madrugada else t).reset_index(drop=True)
Z = StandardScaler().fit_transform(base[x])
notas = {"Z-score (maior |z|)": np.abs(Z).max(axis=1),
         "Isolation Forest": -IsolationForest(n_estimators=300, random_state=42).fit(base[x]).score_samples(base[x]),
         "LOF": -LocalOutlierFactor(n_neighbors=50).fit(Z).negative_outlier_factor_,
         "One-Class SVM": -OneClassSVM(nu=0.01, gamma=0.1).fit(Z).score_samples(Z)}
total = base["fraude"].sum()
placar = {}
for nome, nota in notas.items():
    achou = base["fraude"].values[np.argsort(-nota)[:alertas]].sum()
    placar[nome] = {"fraudes achadas": f"{achou} de {total}", "precisão": round(achou / alertas, 2), "recall": round(achou / total, 2)}
pd.DataFrame(placar).T

# %% [markdown]
# ### 3. Quantos alertas valem a pena?

# %%
metodo = "Isolation Forest"                          # Altere aqui: um nome da tabela anterior
custo_analise = 15                                   # Altere aqui
perda_por_fraude = 260                               # Altere aqui

ordem = base["fraude"].values[np.argsort(-notas[metodo])]
linhas = [{"alertas": n, "fraudes": ordem[:n].sum(), "análises em vão": n - ordem[:n].sum(),
           "ganho (R$)": ordem[:n].sum() * perda_por_fraude - n * custo_analise} for n in [20, 40, 100, 200, 400]]
pd.DataFrame(linhas).set_index("alertas")

# %% [markdown]
# ### 4. A fila de investigação
# A nota decide **quem entra** na fila. O valor pode definir a **ordem** entre os escolhidos.

# %%
fila = base.assign(nota=notas[metodo]).nlargest(alertas, "nota").sort_values("valor", ascending=False)
fila[["compra"] + x + ["nota"]].head(10).round(2)

# %% [markdown]
# ## Nível 3 – Desafio
# ### 5. E quando ninguém sabe quais são as fraudes?
# Plante casos falsos, que você conhece, e veja em que posição da fila cada método os coloca.

# %%
plantados = pd.DataFrame([[900, 3.0, 30, 6],          # Altere aqui: valor, hora, distância e compras no dia
                          [60, 14.0, 60, 1],
                          [250, 20.0, 15, 4]], columns=x)

teste = pd.concat([base[x], plantados], ignore_index=True)
Zt = StandardScaler().fit_transform(teste)
novas = {"Isolation Forest": -IsolationForest(n_estimators=300, random_state=42).fit(teste).score_samples(teste),
         "LOF": -LocalOutlierFactor(n_neighbors=50).fit(Zt).negative_outlier_factor_}
pd.concat([plantados, pd.DataFrame({f"posição: {n}": pd.Series(s).rank(ascending=False).astype(int).values[-len(plantados):] for n, s in novas.items()})], axis=1)

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 2:** com todas as compras, em 40 alertas: LOF, 34 fraudes; Isolation Forest, 24; One-Class SVM, 23; Z-score, 8. Sem a madrugada, restam 26 fraudes: Isolation Forest, 10; One-Class SVM, 8; LOF, 7; Z-score, 5. **O líder mudou.** Boa parte do sucesso do LOF vinha das compras de madrugada, que uma regra simples já resolve.
# - **Item 3:** com o Isolation Forest e todas as compras, o ganho cresce até 200 alertas (R$ 7.920) e cai em 400. De 100 para 200, são só R$ 840 a mais e mais 91 análises em vão. A capacidade da equipe costuma decidir antes da conta.
# - **Item 4:** nas primeiras posições aparecem compras caras. Valor alto não prova nada: confira com o cliente.
# - **Item 5:** a compra de R$ 900, às 3h, fica entre as primeiras nos dois métodos. A de R$ 60, a 60 km, é a 1ª do LOF e só a 240ª do Isolation Forest: ela é estranha em uma única variável. A terceira, um pouco estranha em tudo, fica em 34º no Isolation Forest e em 173º no LOF. Cada método enxerga um tipo de estranheza. (Posições com todas as compras.)
#
# </details>

# %% [markdown]
# ## Para o projeto (CP4)
# 1. Perguntem à equipe quantos casos ela consegue analisar. Esse número vem **antes** do modelo.
# 2. Alerta não é acusação. Escrevam quem confere o caso e o que acontece com a pessoa enquanto isso.
