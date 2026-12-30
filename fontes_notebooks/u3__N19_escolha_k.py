# %% [markdown]
# # N19 – Escolher K: cotovelo, silhueta e repetição
# **Análise Preditiva de Negócios · Aula 19 · em duplas**
#
# **Pergunta de negócio:** quantas campanhas diferentes a Rede Aroeira deve manter?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivo: `clientes_rfv.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. Cotovelo e silhueta

# %%
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

arquivo = "clientes_rfv.csv"
if not os.path.exists(arquivo):          # no Colab, pede o arquivo da base
    from google.colab import files
    files.upload()

from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_samples, silhouette_score
from sklearn.preprocessing import StandardScaler
base = pd.read_csv(arquivo)

# %%
colunas = ["recencia_dias", "compras_ano", "valor_ano"]        # Altere aqui: agora sem "valor_ano"

Z = StandardScaler().fit_transform(base[colunas])
def agrupar(k, dados, semente=42):
    return KMeans(k, n_init=10, random_state=semente).fit(dados)

def evidencias(dados):
    linhas = {}
    for k in range(2, 9):
        m = agrupar(k, dados)
        linhas[k] = {"inércia": m.inertia_, "silhueta": silhouette_score(dados, m.labels_)}
    t = pd.DataFrame(linhas).T
    t["queda da inércia (%)"] = -100 * t["inércia"].pct_change()
    return t.rename_axis("K")

tabela = evidencias(Z)
fig, (e1, e2) = plt.subplots(1, 2, figsize=(10, 3.2))
tabela["inércia"].plot(ax=e1, marker="o", title="Cotovelo"); tabela["silhueta"].plot(ax=e2, marker="o", color="darkorange", title="Silhueta: procure o pico")
plt.tight_layout(); plt.show()
tabela.round(2)

# %% [markdown]
# ## Nível 2 – Modificar
# ### 2. Sem o valor gasto
# Na célula anterior, retire `"valor_ano"` da lista e execute de novo. O melhor K muda? Depois, **recoloque a coluna** e siga.
#
# ### 3. Por dentro de cada grupo

# %%
K = 4                                                # Altere aqui

base["grupo"] = agrupar(K, Z).labels_
base["silhueta"] = silhouette_samples(Z, base["grupo"])
print(base.groupby("grupo")["silhueta"].agg(["mean", "min", "size"]).round(2))
print("Clientes na fronteira:")
base.nsmallest(3, "silhueta").round(2)

# %% [markdown]
# ### 4. Os grupos se repetem?
# Sorteamos 80% dos clientes, agrupamos de novo e comparamos. Nota 1: os mesmos grupos. Nota 0: pura sorte.

# %%
repeticoes = 30                                      # Altere aqui: de 10 a 50

sorteio = np.random.default_rng(42)
for k in [3, 4, 5, 6]:
    original, notas = agrupar(k, Z).labels_, []
    for i in range(repeticoes):
        parte = sorteio.choice(len(Z), 240, replace=False)
        notas.append(adjusted_rand_score(original[parte], agrupar(k, Z[parte], semente=i).labels_))
    print(f"K={k}  concordância média={np.mean(notas):.2f}  pior caso={min(notas):.2f}")

# %% [markdown]
# ### 5. A sua defesa
# Um parágrafo, com **duas** evidências numéricas e **uma** de negócio:
#
# > Usamos ____ segmentos. ____
#
# ## Nível 3 – Desafio
# ### 6. E se não houver grupo nenhum?
# Aqui, os 300 pontos são sorteados. O K-Means devolve grupos do mesmo jeito. Compare a tabela e o gráfico com os dos clientes. Que sinais denunciam que não há grupos?

# %%
acaso = np.random.default_rng(2).uniform(0, 1, (300, 2))
t = evidencias(acaso)
notas = {k: [] for k in t.index}
for i in range(10):
    parte = np.random.default_rng(i).choice(300, 240, replace=False)
    for k in t.index:
        notas[k].append(adjusted_rand_score(agrupar(k, acaso).labels_[parte], agrupar(k, acaso[parte], semente=i).labels_))
t["repetição"] = [np.mean(notas[k]) for k in t.index]
plt.figure(figsize=(4.2, 4)); plt.scatter(acaso[:, 0], acaso[:, 1], c=agrupar(4, acaso).labels_, cmap="tab10", s=18); plt.title("Pontos ao acaso, K = 4"); plt.show()
t.round(2)

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 1:** a inércia cai 59% de 3 para 4 e só 12% de 4 para 5. A silhueta também tem pico em 4: 0,64.
# - **Item 2:** o melhor K continua sendo 4, mas com menos folga: 0,59, contra 0,55 com três grupos. O valor ajuda a separar os Campeões. **Não compare** 0,59 com 0,64 para dizer qual base é melhor: são bases diferentes.
# - **Item 3:** ninguém tem nota negativa. O C005 (0,23) está há 132 dias sem comprar, no meio do caminho entre dois perfis.
# - **Item 4:** com K = 4, os grupos foram os mesmos nas 30 amostras. Com K = 6, a concordância cai para 0,79.
# - **Item 6:** a silhueta é fraca (no máximo 0,43), e o gráfico não mostra espaço vazio entre os grupos. **Atenção:** com K = 4, até a repetição engana (0,96), porque o quadrado sempre se divide em quatro cantos. Nenhum número prova sozinho que existem grupos. Olhe o gráfico e pergunte se cada grupo pede uma ação diferente.
#
# </details>

# %% [markdown]
# ## Para o projeto
# 1. Juntem as três evidências: números, repetição e **capacidade de atender** os grupos.
# 2. “Não encontramos segmentos claros” é um resultado válido, desde que as contas apareçam.
