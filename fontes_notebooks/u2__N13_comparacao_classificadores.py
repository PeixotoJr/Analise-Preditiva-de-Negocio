# %% [markdown]
# # N13 – Oito classificadores na mesma base
# **Análise Preditiva de Negócios · Aula 13 · em duplas**
#
# **Pergunta de negócio:** quem vai cancelar o clube no próximo mês, e que modelo vale a pena usar para avisar?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivo: `cancelamento.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. O modelo de 90% que não serve

# %%
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import warnings; warnings.filterwarnings("ignore")

arquivo = "cancelamento.csv"
if not os.path.exists(arquivo):          # no Colab, pede o arquivo da base
    from google.colab import files
    files.upload()

from sklearn.model_selection import train_test_split
clube = pd.read_csv(arquivo)
x = ["meses_clube", "compras_mes", "dias_sem_comprar", "reclamacoes", "usa_app", "cupons_mes"]
Xtr, Xte, ytr, yte = train_test_split(clube[x], clube["cancelou"], test_size=0.3,
                                      stratify=clube["cancelou"], random_state=42)
print("Teste:", len(yte), "clientes,", yte.sum(), "vão cancelar")
print("Dizer sempre 'ninguém cancela' acerta", round(100 * (yte == 0).mean(), 1), "% e encontra 0 cancelamentos")

# %% [markdown]
# ### 2. O efeito dos pesos

# %%
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, precision_score, recall_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
linhas = {}
for nome, pesos in {"Sem pesos": None, "Com pesos": "balanced"}.items():
    m = make_pipeline(StandardScaler(), LogisticRegression(class_weight=pesos)).fit(Xtr, ytr)
    c = m.predict(Xte)
    linhas[nome] = {"avisados": c.sum(), "precisão": precision_score(yte, c), "recall": recall_score(yte, c), "F1": f1_score(yte, c)}
pd.DataFrame(linhas).T.astype({"avisados": int}).round(2)

# %% [markdown]
# ### 3. Os oito modelos
# A célula só prepara e ajusta. Pode levar alguns segundos.

# %%
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
def esc(m): return make_pipeline(StandardScaler(), m)      # padroniza antes
modelos = {
    "Logística": esc(LogisticRegression()), "KNN": esc(KNeighborsClassifier(45)), "Naive Bayes": GaussianNB(),
    "SVM": esc(SVC(kernel="linear", class_weight="balanced")),
    "Árvore": DecisionTreeClassifier(max_depth=4, min_samples_leaf=40, random_state=42),
    "Floresta": RandomForestClassifier(n_estimators=300, min_samples_leaf=10, random_state=42),
    "Boosting": GradientBoostingClassifier(n_estimators=100, max_depth=2, random_state=42),
    "Rede neural": esc(MLPClassifier((8,), alpha=1, max_iter=2000, random_state=42))}

def risco(m, X):                                     # a SVM dá uma nota, e não uma probabilidade
    return m.predict_proba(X)[:, 1] if hasattr(m, "predict_proba") else m.decision_function(X)
notas = {nome: risco(m.fit(Xtr, ytr), Xte) for nome, m in modelos.items()}
print(len(notas), "modelos ajustados")

# %% [markdown]
# ## Nível 2 – Modificar
# ### 4. O placar
# Execute com 150 avisos. Depois mude para **100**. A ordem dos modelos muda?

# %%
avisar = 150                                         # Altere aqui: agora 100

from sklearn.metrics import roc_auc_score
placar = {}
for nome, p in notas.items():
    lista = pd.Series(p).rank(method="first", ascending=False).values <= avisar
    vp = yte.values[lista].sum()
    placar[nome] = {"AUC": roc_auc_score(yte, p), "alcançados": vp, "precisão": vp / avisar, "recall": vp / yte.sum()}
print("Ao acaso, seriam cerca de", round(avisar * yte.mean()), "cancelamentos alcançados")
pd.DataFrame(placar).T.astype({"alcançados": int}).sort_values(["alcançados", "AUC"], ascending=False).round(2)

# %% [markdown]
# ### 5. As curvas ROC

# %%
mostrar = ["Logística", "Árvore", "Boosting"]          # Altere aqui: nomes do placar

from sklearn.metrics import roc_curve
for nome in mostrar:
    falsos, acertos, _ = roc_curve(yte, notas[nome])
    plt.plot(falsos, acertos, label=f"{nome} (AUC {roc_auc_score(yte, notas[nome]):.2f})")
plt.plot([0, 1], [0, 1], "--", color="gray", label="Sorteio")
plt.xlabel("Alarmes falsos"); plt.ylabel("Recall"); plt.title("Quanto mais alta, melhor"); plt.legend(); plt.show()

# %% [markdown]
# ### 6. O que a floresta mais usou
# Importância não diz a direção do efeito, nem que a variável **causa** o cancelamento.

# %%
pd.Series(modelos["Floresta"].feature_importances_, index=x).sort_values(ascending=False).round(2)

# %% [markdown]
# ## Nível 3 – Desafio
# ### 7. AUC boa demais
# Um colega acrescentou a coluna `ligou_para_cancelar` e a AUC disparou. Execute e explique o que está errado.

# %%
sorteio = np.random.default_rng(1)
def com_coluna_nova(X, y):                           # quem cancela quase sempre ligou antes de sair
    ligou = np.where(y == 1, sorteio.random(len(y)) < 0.95, sorteio.random(len(y)) < 0.02).astype(int)
    return X.assign(ligou_para_cancelar=ligou)

Ztr, Zte = com_coluna_nova(Xtr, ytr), com_coluna_nova(Xte, yte)
m = esc(LogisticRegression()).fit(Ztr, ytr)
print("AUC sem a coluna:", round(roc_auc_score(yte, notas["Logística"]), 2))
print("AUC com a coluna:", round(roc_auc_score(yte, risco(m, Zte)), 2))

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 2:** sem pesos, 19 avisados e recall de 13%. Com pesos, 259 avisados e recall de 70%, mas a precisão cai de 58% para 23%. Os pesos inflam as probabilidades: não as leia como chance real.
# - **Item 4:** com 150 avisos, os modelos alcançam de 39 a 45 cancelamentos. Com 100, de 30 a 35. **A ordem muda**: a árvore e a floresta, que estavam no topo, passam para o meio. Quando a ordem depende de um detalhe desses, os modelos estão empatados.
# - **Item 5:** a AUC resume a curva inteira. A árvore tem a menor AUC, mas empata com a logística quando se avisam 100 clientes.
# - **Item 7:** é vazamento. O cliente liga para cancelar quando a decisão já foi tomada. No dia em que a empresa precisa avisar, essa coluna ainda está vazia.
#
# </details>

# %% [markdown]
# ## Para o projeto (CP3)
# 1. Escolham **dois** modelos: um simples e um mais flexível. Comparem na mesma base e com a mesma medida.
# 2. Completem a frase: “Escolhemos ___ porque o alvo é ___, temos ___ casos e o decisor precisa de ___. A referência é ___.”
