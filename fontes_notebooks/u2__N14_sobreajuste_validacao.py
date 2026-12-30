# %% [markdown]
# # N14 – Sobreajuste, validação cruzada, Ridge e Lasso
# **Análise Preditiva de Negócios · Aula 14 · em duplas**
#
# **Pergunta de negócio:** o modelo que brilhou na apresentação vai funcionar no mês que vem?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivos: `cancelamento.csv` e `lojas.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. A curva de treino e validação
# A árvore cresce, e nós medimos a AUC nos clientes do treino e na validação cruzada.

# %%
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import warnings; warnings.filterwarnings("ignore")

for arquivo in ["cancelamento.csv", "lojas.csv"]:
    if not os.path.exists(arquivo):      # no Colab, pede os arquivos da base
        from google.colab import files
        files.upload()

from sklearn.model_selection import train_test_split
clube = pd.read_csv("cancelamento.csv")
x = ["meses_clube", "compras_mes", "dias_sem_comprar", "reclamacoes", "usa_app", "cupons_mes"]
Xtr, Xte, ytr, yte = train_test_split(clube[x], clube["cancelou"], test_size=0.3,
                                      stratify=clube["cancelou"], random_state=42)

# %%
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_predict, cross_val_score
from sklearn.metrics import roc_auc_score
from sklearn.tree import DecisionTreeClassifier
cv = StratifiedKFold(5, shuffle=True, random_state=42)

def curva(criar, profundidades):
    linhas = []
    for p in profundidades:
        m = criar(p).fit(Xtr, ytr)
        fora = cross_val_predict(criar(p), Xtr, ytr, cv=cv, method="predict_proba")[:, 1]    # cada cliente, por um modelo que não o viu
        linhas.append({"profundidade": p, "treino": roc_auc_score(ytr, m.predict_proba(Xtr)[:, 1]),
                       "validação": roc_auc_score(ytr, fora)})
    return pd.DataFrame(linhas).set_index("profundidade")

arvores = curva(lambda p: DecisionTreeClassifier(max_depth=p, random_state=42), range(1, 13))
arvores.plot(marker="o", figsize=(7, 3.8), color=["#004af7", "darkorange"])
plt.ylabel("AUC"); plt.title("Árvore: o treino sobe sempre; a validação, não"); plt.show()
arvores.round(2).T

# %% [markdown]
# **Escolha o ponto.** Em que profundidade você pararia? Escreva a justificativa em uma frase:
#
# > 
#
# ### 2. Cinco notas em vez de uma

# %%
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
modelos = {"Logística": make_pipeline(StandardScaler(), LogisticRegression()),
           "Árvore": DecisionTreeClassifier(max_depth=4, min_samples_leaf=40, random_state=42),
           "Floresta": RandomForestClassifier(n_estimators=300, min_samples_leaf=10, random_state=42)}

partes = 5                                           # Altere aqui: agora 10
cv_novo = StratifiedKFold(partes, shuffle=True, random_state=42)
for nome, m in modelos.items():
    auc = cross_val_score(m, Xtr, ytr, cv=cv_novo, scoring="roc_auc")
    print(f"{nome:10s} média={auc.mean():.3f}  desvio={auc.std():.3f}  menor={auc.min():.2f}  maior={auc.max():.2f}")

# %% [markdown]
# ## Nível 2 – Modificar
# ### 3. Dez partes
# Mude `partes` para **10** e execute de novo. O que mudou na média? E no desvio? Cada parte do simulado passou a ter quantos clientes?
#
# ### 4. A floresta decora tanto quanto a árvore?
# A célula leva cerca de meio minuto.

# %%
minimo_na_folha = 1                                  # Altere aqui: depois teste 10

florestas = curva(lambda p: RandomForestClassifier(100, max_depth=p, min_samples_leaf=minimo_na_folha, random_state=42, n_jobs=-1),
                  [1, 2, 4, 6, 8, 10, 12])
junto = florestas.join(arvores, lsuffix=" (floresta)", rsuffix=" (árvore)")
junto.plot(marker="o", figsize=(7, 3.8), color=["#004af7", "#d96c00", "#a9c4ff", "#f3c99b"])
plt.ylabel("AUC"); plt.title("Floresta e árvore"); plt.show()
junto.round(2)

# %% [markdown]
# ### 5. Dois freios na regressão das lojas
# O Ridge encolhe os coeficientes. O Lasso encolhe e **zera** os que não ajudam.

# %%
from sklearn.linear_model import Lasso, LassoCV, LinearRegression, RidgeCV
lojas = pd.read_csv("lojas.csv")
lojas["shopping"] = (lojas["tipo_ponto"] == "shopping").astype(int)
xl = ["area_m2", "vagas", "fluxo_dia", "divulgacao_mil", "shopping", "idade_gerente", "dist_praia_km"]
Z, y = StandardScaler().fit_transform(lojas[xl]), lojas["faturamento_mil"]

forca = 20                                           # Altere aqui: força do seu Lasso, de 0.1 a 60
lasso = LassoCV(cv=5, random_state=42).fit(Z, y)
print("Força escolhida pela validação cruzada:", round(lasso.alpha_, 2))
pd.DataFrame({"Comum": LinearRegression().fit(Z, y).coef_,
              "Ridge": RidgeCV(np.logspace(-2, 3, 30)).fit(Z, y).coef_,
              "Lasso": lasso.coef_, "Seu Lasso": Lasso(forca).fit(Z, y).coef_}, index=xl).round(1)

# %% [markdown]
# ## Nível 3 – Desafio
# ### 6. Vazamento por seleção
# São 100 clientes, 1.000 variáveis sorteadas e um alvo de cara ou coroa. Não há nada a aprender. Por que um dos procedimentos parece ótimo?

# %%
from sklearn.feature_selection import SelectKBest, f_classif
antes, dentro = [], []
for k in range(10):
    r = np.random.default_rng(k)
    X0, y0 = r.normal(size=(100, 1000)), r.integers(0, 2, 100)
    cv0 = StratifiedKFold(5, shuffle=True, random_state=k)
    escolhidas = SelectKBest(f_classif, k=20).fit_transform(X0, y0)              # escolhe vendo todo mundo
    antes.append(cross_val_score(LogisticRegression(), escolhidas, y0, cv=cv0).mean())
    tubo = make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression())     # escolhe dentro de cada rodada
    dentro.append(cross_val_score(tubo, X0, y0, cv=cv0).mean())
print("Escolher antes de dividir:  ", round(np.mean(antes), 2))
print("Escolher dentro da rodada:  ", round(np.mean(dentro), 2))

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 1:** na profundidade 4, a validação chega a 0,74, o maior valor. Depois, o treino continua subindo e a validação cai para cerca de 0,60. Exemplo de frase: “Paramos em 4 porque, a partir daí, só o treino melhora”.
# - **Item 3:** as médias quase não mudam (logística, de 0,810 para 0,812). O desvio aumenta (de 0,030 para 0,041), porque cada parte tem só 210 clientes, dos quais cerca de 20 cancelam. Logística e floresta continuam empatadas.
# - **Item 4:** a floresta também decora o **treino**: chega a 1,00. A diferença está na validação, que cai bem menos que a da árvore (que vai a cerca de 0,60). A média de muitas árvores compensa os exageros de cada uma. Com pelo menos 10 clientes por folha, ela decora menos: o treino para em 0,93.
# - **Item 5:** o Lasso da validação cruzada zera vagas, idade do gerente e distância da praia: sobra o modelo B. Com força 20, o freio já é exagerado e encolhe até o que ajuda. Com 40, sobra só o fluxo.
# - **Item 6:** quem escolhe antes de dividir usa também os clientes do simulado. O resultado de 83% é miragem; o honesto, perto de 50%, é o esperado para cara ou coroa.
#
#
# </details>

# %% [markdown]
# ## Para o projeto (CP3)
# 1. Guardem o teste **hoje** e não olhem mais. Comparem os modelos só com a validação cruzada (ou com *backtesting*, se for série temporal).
# 2. Coloquem escala, preenchimento e modelo no mesmo `make_pipeline`. Assim, nada vaza.
