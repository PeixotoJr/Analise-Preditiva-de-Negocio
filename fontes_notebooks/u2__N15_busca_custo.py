# %% [markdown]
# # N15 – Busca de hiperparâmetros e custo do erro
# **Análise Preditiva de Negócios · Aula 15 · em duplas**
#
# **Pergunta de negócio:** a partir de que risco vale a pena dar um brinde para o cliente não sair?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivos: `cancelamento.csv` e `lojas.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. Preparar

# %%
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

for arquivo in ["cancelamento.csv", "lojas.csv"]:
    if not os.path.exists(arquivo):      # no Colab, pede os arquivos da base
        from google.colab import files
        files.upload()

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV, RandomizedSearchCV, StratifiedKFold, cross_val_predict, train_test_split
clube = pd.read_csv("cancelamento.csv")
x = ["meses_clube", "compras_mes", "dias_sem_comprar", "reclamacoes", "usa_app", "cupons_mes"]
Xtr, Xte, ytr, yte = train_test_split(clube[x], clube["cancelou"], test_size=0.3,
                                      stratify=clube["cancelou"], random_state=42)
cv = StratifiedKFold(5, shuffle=True, random_state=42)

# %% [markdown]
# ### 2. Grade e sorteio
# A grade ajusta 180 florestas. Leva de meio minuto a dois minutos.

# %%
grade = {"max_depth": [3, 6, 9, None], "min_samples_leaf": [5, 20, 50], "max_features": [1, 2, 4]}
rf = RandomForestClassifier(n_estimators=100, random_state=42)
gs = GridSearchCV(rf, grade, cv=cv, scoring="roc_auc", n_jobs=-1).fit(Xtr, ytr)
print("Grade, 36 combinações:   ", round(gs.best_score_, 3), gs.best_params_)

# %%
tentativas = 10                                      # Altere aqui: 5, 10 ou 20
semente = 42                                         # Altere aqui: outro número, outro sorteio

rs = RandomizedSearchCV(rf, grade, n_iter=tentativas, cv=cv, scoring="roc_auc", random_state=semente, n_jobs=-1).fit(Xtr, ytr)
print(f"Sorteio, {tentativas} combinações:", round(rs.best_score_, 3), rs.best_params_)

# %% [markdown]
# **Pense:** a logística, sem busca, tinha AUC média de 0,810 na mesma validação cruzada. Valeu o esforço?
#
# ## Nível 2 – Modificar
# ### 3. O preço de cada erro
# Execute com o brinde de R$ 50. Depois mude o custo do FP para **R$ 150**. Para onde vai o limiar?

# %%
custo_fn = 500                                       # cliente que sai sem aviso
custo_fp = 50                                        # Altere aqui: agora 150

def custo(y, p, limiar):
    aviso = p >= limiar
    return custo_fn * ((y == 1) & ~aviso).sum() + custo_fp * ((y == 0) & aviso).sum()

modelo = gs.best_estimator_
prob = cross_val_predict(modelo, Xtr, ytr, cv=cv, method="predict_proba")[:, 1]     # escolhe no treino
limiares = np.arange(0.02, 0.61, 0.01)
custos = [custo(ytr, prob, l) for l in limiares]
melhor = limiares[int(np.argmin(custos))]

plt.plot(limiares, np.array(custos) / 1000, linewidth=3)
plt.axvline(melhor, color="darkorange", linestyle="--")
plt.xlabel("Limiar"); plt.ylabel("Custo no treino (R$ mil)"); plt.title(f"Menor custo no limiar {melhor:.2f}"); plt.show()
print("Atalho: FP / (FP + FN) =", round(custo_fp / (custo_fp + custo_fn), 2))

# %% [markdown]
# ### 4. Conferir no teste, uma vez

# %%
ptest = modelo.predict_proba(Xte)[:, 1]
sem_acao = custo_fn * yte.sum()
for nome, l in {"Padrão": 0.5, "Menor custo": melhor}.items():
    c = custo(yte, ptest, l)
    print(f"{nome:12s} limiar {l:.2f}: avisados={(ptest >= l).sum():3d}  custo=R$ {c:6d}  economia={1 - c / sem_acao:.0%}")
print(f"Sem ação: R$ {sem_acao}")

# %% [markdown]
# **Frase da entrega:**
#
# > Com limiar ____, o custo é R$ ____, ____% menor que sem modelo.
#
# ## Nível 3 – Desafio
# ### 5. E se o brinde não segurar todo mundo?
# Até aqui, todo cliente avisado ficava. Refaça a conta com uma eficácia menor. A partir de que ponto o programa deixa de valer a pena?

# %%
eficacia = 0.40                                      # Altere aqui: de 0 a 1

aviso = ptest >= melhor
avisados, iam_sair = aviso.sum(), (aviso & (yte.values == 1)).sum()
gasto = custo_fp * avisados                          # agora todo brinde custa, inclusive o que dá certo
mantido = eficacia * iam_sair * custo_fn
print(f"{avisados} brindes: R$ {gasto} | receita mantida: R$ {mantido:.0f} | saldo: R$ {mantido - gasto:.0f}")
print(f"Eficácia que empata: {gasto / (iam_sair * custo_fn):.0%}")

# %% [markdown]
# ### 6. AIC e BIC: comparar regressões sem gastar dados
# Escreva o **seu** modelo na última linha e tente vencer o B.

# %%
import statsmodels.formula.api as smf
lojas = pd.read_csv("lojas.csv")
formulas = {
    "A": "faturamento_mil ~ divulgacao_mil",
    "B": "faturamento_mil ~ divulgacao_mil + fluxo_dia + area_m2 + tipo_ponto",
    "C": "faturamento_mil ~ divulgacao_mil + fluxo_dia + area_m2 + tipo_ponto + idade_gerente + dist_praia_km + vagas",
    "Seu": "faturamento_mil ~ divulgacao_mil + fluxo_dia + area_m2 + tipo_ponto + vagas"}      # Altere aqui
ajustes = {n: smf.ols(f, lojas).fit() for n, f in formulas.items()}
pd.DataFrame({n: {"AIC": m.aic, "BIC": m.bic} for n, m in ajustes.items()}).T.round(1)

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 2:** o sorteio de 10 chega a 0,804, contra 0,809 da grade, com 28% do trabalho. A logística simples tinha 0,810. Aqui, a busca não compensou. Variáveis melhores costumam render mais.
# - **Item 3:** com o FP a R$ 150, o limiar sobe de 0,14 para **0,18**: a empresa passa a avisar menos gente. O atalho sobe de 0,09 para 0,23. Os dois não coincidem porque as chances são estimativas e a curva é quase plana perto do mínimo.
# - **Item 4:** com R$ 50, “com limiar 0,14, o custo é R$ 24.450, 43% menor que sem modelo”. Com R$ 150, o custo é R$ 38.600, só 10% menor, com 118 avisados.
# - **Item 5:** com brinde de R$ 50 e eficácia de 40%, o saldo é de só R$ 350. O empate fica em 39%. Com brinde de R$ 150, o empate passa de 100%: o programa não se paga nem se todos ficarem. A economia de 10% do item 4 existia só porque aquela conta não cobrava o brinde de quem ficou.
# - **Item 6:** entre A, B e C, o B vence nos dois critérios. O modelo que já vem escrito, B mais vagas, divide o júri: vence por pouco no AIC (1.085,1 contra 1.085,8) e perde no BIC (1.101,8 contra 1.099,8), que cobra mais por variável. Diferença assim é empate, e no empate fica o mais simples: B.
#
#
# </details>

# %% [markdown]
# ## Para o projeto (CP3)
# 1. Quanto custa um falso positivo e um falso negativo no seu problema? Se não souberem, estimem uma faixa e calculem o **ponto de virada**.
# 2. Escolham o limiar no treino. No teste, só confiram.
