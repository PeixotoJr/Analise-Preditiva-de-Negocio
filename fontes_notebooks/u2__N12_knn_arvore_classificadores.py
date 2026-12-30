# %% [markdown]
# # N12 – KNN, árvore e cinco classificadores
# **Análise Preditiva de Negócios · Aula 12 · em duplas**
#
# **Pergunta de negócio:** quem pode deixar de pagar, e quem pode deixar o clube?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivos: `crediario.csv` e `cancelamento.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. KNN no crediário
# O KNN mede distâncias. Por isso, padronizamos antes.

# %%
import os
import numpy as np
import pandas as pd

for arquivo in ["crediario.csv", "cancelamento.csv"]:
    if not os.path.exists(arquivo):      # no Colab, pede os arquivos da base
        from google.colab import files
        files.upload()

from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
cred = pd.read_csv("crediario.csv")
x = ["atraso_dias", "renda_comprometida", "meses_cadastro"]
Xtr, Xte, ytr, yte = train_test_split(cred[x], cred["inadimplente"], test_size=0.3,
                                      stratify=cred["inadimplente"], random_state=42)

valores_k = [1, 5, 15, 45, 151]                      # Altere aqui, se quiser
for k in valores_k:
    knn = make_pipeline(StandardScaler(), KNeighborsClassifier(k)).fit(Xtr, ytr)
    print(f"K={k:3d}  acerto no treino={knn.score(Xtr, ytr):.2f}  no teste={knn.score(Xte, yte):.2f}")

# %% [markdown]
# **Pense:** com K = 1, o acerto no treino é 100%. Isso é bom?
#
# ### 2. Uma árvore no clube de vantagens

# %%
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, plot_tree
clube = pd.read_csv("cancelamento.csv")
xc = ["meses_clube", "compras_mes", "dias_sem_comprar", "reclamacoes", "usa_app", "cupons_mes"]
Ctr, Cte, ctr, cte = train_test_split(clube[xc], clube["cancelou"], test_size=0.3,
                                      stratify=clube["cancelou"], random_state=42)
profundidade = 2                                     # Altere aqui: 2 ou 3
arvore = DecisionTreeClassifier(max_depth=profundidade, min_samples_leaf=40, random_state=42).fit(Ctr, ctr)
plt.figure(figsize=(6 * profundidade, 5))
plot_tree(arvore, feature_names=xc, class_names=["fica", "cancela"], filled=True, impurity=False, fontsize=9)
plt.show()

# %% [markdown]
# ### 3. O risco de cada grupo
# A classe de quase todo grupo é “fica”, porque só 9,6% cancelam. O que importa é a **taxa** de cada um.

# %%
folha = arvore.apply(Ctr)
grupos = pd.DataFrame({"grupo": folha, "cancelou": ctr.values}).groupby("grupo")["cancelou"].agg(["count", "mean"])
grupos.columns = ["clientes", "taxa"]
grupos["vezes a média"] = grupos["taxa"] / ctr.mean()
grupos.sort_values("taxa", ascending=False).round(2)

# %% [markdown]
# ## Nível 2 – Modificar
# ### 4. Três regras para o gerente
# Mude a profundidade para **3** na célula do item 2 e execute os itens 2 e 3 de novo. Escreva três regras, sem termos técnicos: quem é o grupo, qual é o risco e o que fazer.
#
# > 1. 
# > 2. 
# > 3. 
#
# ### 5. Cinco classificadores na mesma prova
# Cada modelo ordena os 300 clientes do teste. A loja recusa os de maior risco. Execute com 78 e depois com **50**.

# %%
recusar = 78                                         # Altere aqui: agora 50

from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB
from sklearn.svm import SVC
modelos = {"Logística": LogisticRegression(C=1e6, max_iter=5000),
           "KNN": make_pipeline(StandardScaler(), KNeighborsClassifier(45)),
           "Naive Bayes": GaussianNB(),
           "Árvore": DecisionTreeClassifier(max_depth=4, min_samples_leaf=40, random_state=42),
           "SVM": make_pipeline(StandardScaler(), SVC(kernel="linear", class_weight="balanced"))}
placar = {}
for nome, m in modelos.items():
    m.fit(Xtr, ytr)
    risco = m.decision_function(Xte) if nome == "SVM" else m.predict_proba(Xte)[:, 1]
    escolhidos = np.argsort(-risco, kind="stable")[:recusar]
    achou = yte.values[escolhidos].sum()
    placar[nome] = {"maus achados": achou, "bons recusados": recusar - achou, "precisão": achou / recusar, "recall": achou / yte.sum()}
print("Ao acaso, seriam cerca de", round(recusar * yte.mean()))
pd.DataFrame(placar).T.astype({"maus achados": int, "bons recusados": int}).round(2)

# %% [markdown]
# ## Nível 3 – Desafio
# ### 6. E se eu esquecer de padronizar?
# Aqui, o atraso é medido em **horas**. O cliente é o mesmo; só mudou a unidade. O que acontece com os vizinhos?

# %%
k = 5                                                # Altere aqui
horas = lambda t: t.assign(atraso_dias=t["atraso_dias"] * 24)
um = Xte.iloc[[0]]                                   # um cliente do teste
print("Cliente:", um.iloc[0].to_dict())
for nome, base, alvo in [("Em dias", Xtr, um), ("Em horas", horas(Xtr), horas(um))]:
    for tipo, passo in [("sem padronizar", []), ("padronizado", [StandardScaler()])]:
        m = make_pipeline(*passo, KNeighborsClassifier(k)).fit(base, ytr)
        a = m[:-1].transform(alvo) if passo else alvo
        vizinhos = Xtr.iloc[m[-1].kneighbors(a, return_distance=False)[0]].index.tolist()
        print(f"{nome:8s} {tipo:15s} vizinhos: {vizinhos}")

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 1:** com K = 1, cada cliente é o próprio vizinho mais próximo. O modelo decorou: no teste, acerta 72%, menos que os 78% de aprovar todo mundo.
# - **Item 4 (profundidade 3), exemplos:** “Reclamou duas vezes ou mais e tem até 15 meses de clube: 54% cancelam. Ligar hoje.” “Sumiu há mais de 44 dias, compra até 3 vezes por mês e não usa o app: 48% cancelam. Oferecer ajuda com o app e um motivo para voltar.” “Comprou nos últimos 15 dias e quase não reclama: 3% cancelam. Não incomodar.”
# - **Item 5:** recusando 78, acham de 24 a 29 maus pagadores. Recusando 50, acham de 19 a 22; ao acaso, seriam cerca de 11. Poucos clientes separam o primeiro do último: é empate. A árvore dá a mesma nota a muitos clientes, e a ordem da lista desempata.
# - **Item 6:** sem padronizar, os vizinhos mudam com a unidade. Padronizando, são os mesmos em dias e em horas. A distância deixa de depender de como alguém escolheu medir.
#
# </details>

# %% [markdown]
# ## Para o projeto
# 1. Comece pela logística ou por uma árvore pequena. O que vier depois precisa **vencer** esse resultado.
# 2. Escreva uma regra do seu problema em linguagem de gerente. Se ninguém entender, simplifique.
