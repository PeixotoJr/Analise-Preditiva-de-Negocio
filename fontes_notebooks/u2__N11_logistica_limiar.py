# %% [markdown]
# # N11 – Regressão logística e limiar
# **Análise Preditiva de Negócios · Aula 11 · em duplas**
#
# **Pergunta de negócio:** a partir de que risco a loja deve recusar uma venda no crediário?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivo: `crediario.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. A base e a separação
# O `stratify` mantém a mesma proporção de maus pagadores no treino e no teste.

# %%
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

arquivo = "crediario.csv"
if not os.path.exists(arquivo):          # no Colab, pede o arquivo da base
    from google.colab import files
    files.upload()

from sklearn.model_selection import train_test_split
cred = pd.read_csv(arquivo)
x = ["atraso_dias", "renda_comprometida", "meses_cadastro"]
Xtr, Xte, ytr, yte = train_test_split(cred[x], cred["inadimplente"], test_size=0.3,
                                      stratify=cred["inadimplente"], random_state=42)
print("Clientes:", len(cred), "| não pagaram:", cred["inadimplente"].sum())
print("Teste:", len(yte), "clientes,", yte.sum(), "não pagaram")
print("Acurácia de aprovar todo mundo:", round((yte == 0).mean(), 2))

# %% [markdown]
# ### 2. O modelo soma pontos

# %%
from sklearn.linear_model import LogisticRegression
logit = LogisticRegression(C=1e6, max_iter=5000).fit(Xtr, ytr)    # C alto: sem penalização
print("Intercepto:", logit.intercept_[0].round(2))
for nome, b in zip(x, logit.coef_[0]):
    print(f"{nome:19s} coeficiente {b:6.3f} | razão de chances para +10: {np.exp(10 * b):.2f}")

# %% [markdown]
# **Leitura:** com 10 dias a mais de atraso, a *chance* (odds) de não pagar é multiplicada por 1,64. Não são “64 pontos percentuais a mais”.
#
# ## Nível 2 – Modificar
# ### 3. Um cliente novo

# %%
cliente = {"atraso_dias": 30, "renda_comprometida": 50, "meses_cadastro": 12}   # Altere aqui

novo = pd.DataFrame([cliente])[x]
z = logit.intercept_[0] + (novo.values[0] * logit.coef_[0]).sum()
print("Pontos (z):", round(z, 2))
print("Chance pela conta:", round(1 / (1 + np.exp(-z)), 2), "| pelo Python:", logit.predict_proba(novo)[0, 1].round(2))

# %% [markdown]
# ### 4. A matriz com o seu limiar
# Execute com 0,5. Depois use **0,4** e responda: quantos bons clientes são recusados?

# %%
limiar = 0.5                                         # Altere aqui: de 0.05 a 0.7

from sklearn.metrics import confusion_matrix
prob = logit.predict_proba(Xte)[:, 1]                # chance estimada de não pagar
def medir(limiar):
    vn, fp, fn, vp = confusion_matrix(yte, prob >= limiar).ravel()
    return {"limiar": limiar, "recusados": vp + fp, "maus achados (VP)": vp, "bons recusados (FP)": fp, "maus aprovados (FN)": fn,
            "acurácia": (vp + vn) / len(yte), "precisão": vp / max(vp + fp, 1), "recall": vp / (vp + fn)}

m = medir(limiar)
pd.DataFrame([[len(yte) - m["recusados"] - m["maus aprovados (FN)"], m["bons recusados (FP)"]],
              [m["maus aprovados (FN)"], m["maus achados (VP)"]]],
             index=["Pagou", "Não pagou"], columns=["Aprovado", "Recusado"])

# %% [markdown]
# ### 5. Limiares lado a lado

# %%
limiares = [0.5, 0.4, 0.3, 0.2]                      # Altere aqui, se quiser

pd.DataFrame([medir(l) for l in limiares]).set_index("limiar").round(2)

# %% [markdown]
# **Escreva a frase da entrega**, com dois limiares da tabela:
#
# > Com limiar ____, a loja ganha ____ e perde ____. Com limiar ____, ganha ____ e perde ____.
#
# ### 6. Ver a troca

# %%
grade = np.arange(0.05, 0.61, 0.01)
curva = pd.DataFrame([medir(l) for l in grade])
plt.plot(grade, curva["precisão"], label="Precisão", linewidth=3)
plt.plot(grade, curva["recall"], label="Recall", linewidth=3)
plt.axvline(limiar, color="darkorange", linestyle="--", label="Seu limiar")
plt.xlabel("Limiar"); plt.title("Baixar o limiar aumenta o recall"); plt.legend(); plt.show()

# %% [markdown]
# ## Nível 3 – Desafio
# ### 7. Uma terceira saída
# Aprovar ou recusar não são as únicas opções. Crie uma **faixa do meio**, em que a loja pede entrada. Que faixa você defenderia para a gerência?

# %%
aprova_ate, recusa_de = 0.20, 0.50                   # Altere aqui

faixa = pd.cut(prob, [0, aprova_ate, recusa_de, 1], labels=["Aprovar", "Pedir entrada", "Recusar"], right=False)
tabela = pd.DataFrame({"faixa": faixa, "nao_pagou": yte.values}).groupby("faixa", observed=False)["nao_pagou"].agg(["count", "sum", "mean"])
tabela.columns = ["clientes", "não pagaram", "taxa"]
tabela.round(2)

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 3:** é o Bruno do slide, com 60%. Ana (5, 20, 36) tem 8%; Carla (60, 60, 6), 91%.
# - **Item 4:** com 0,4, a loja recusa 36 clientes: 16 maus e **20 bons**. Outros 51 maus pagadores são aprovados.
# - **Item 5:** a acurácia fica entre 61% e 79%. A maior é a do limiar 0,5, que acha só 11 dos 67. Acurácia alta não quer dizer decisão boa.
# - **Item 7:** com 0,20 e 0,50, 158 clientes são aprovados (13% não pagam), 123 vão para a faixa do meio (28%) e 19 são recusados (58%). Não há faixa certa: ela depende da margem da venda e do que a loja consegue conferir.
#
# </details>

# %% [markdown]
# ## Para o projeto
# 1. Qual é a classe positiva do seu problema? Quantos casos ela tem?
# 2. Escreva, em uma linha cada, o que é um falso positivo e um falso negativo para o seu cliente.
