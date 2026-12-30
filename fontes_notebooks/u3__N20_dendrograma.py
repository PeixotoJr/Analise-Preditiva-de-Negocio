# %% [markdown]
# # N20 – Clusterização hierárquica e dendrograma
# **Análise Preditiva de Negócios · Aula 20 · em duplas**
#
# **Pergunta de negócio:** quantas listas de estoque criar para as 24 lojas, e que lojas recebem cada uma?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivos: `lojas_perfil.csv` e `clientes_rfv.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. A conta feita à mão
# Cinco lojas e a ligação simples: a distância entre dois grupos é a dos seus membros mais próximos.

# %%
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

for arquivo in ["lojas_perfil.csv", "clientes_rfv.csv"]:
    if not os.path.exists(arquivo):      # no Colab, pede os arquivos da base
        from google.colab import files
        files.upload()

from scipy.cluster.hierarchy import dendrogram, fcluster, linkage
from sklearn.preprocessing import StandardScaler
vendas = np.array([[2], [3], [8], [10], [16]])       # A, B, C, D e E, em R$ mil por dia
print("Alturas das uniões:", linkage(vendas, "single")[:, 2])

# %% [markdown]
# ### 2. O dendrograma das 24 lojas

# %%
ligacao = "ward"                                     # Altere aqui: "single", "complete" ou "average"

lojas = pd.read_csv("lojas_perfil.csv").set_index("loja")
Z = StandardScaler().fit_transform(lojas)
arvore = linkage(Z, method=ligacao)
plt.figure(figsize=(10, 4))
dendrogram(arvore, labels=lojas.index)
plt.ylabel("Altura da união"); plt.title(f"24 lojas, ligação {ligacao}"); plt.show()
print("Alturas das cinco últimas uniões:", arvore[-5:, 2].round(1))

# %% [markdown]
# **Onde cortar?** Procure onde as alturas disparam. Aqui, dois cortes podem ser defendidos. Quais?
#
# ## Nível 2 – Modificar
# ### 3. Do corte ao perfil
# Execute com três grupos. Depois corte em **dois**. Quem se junta?

# %%
quantos = 3                                          # Altere aqui: agora 2

lojas["grupo"] = fcluster(arvore, t=quantos, criterion="maxclust")
perfil = lojas.groupby("grupo").mean().round(0).astype(int)
perfil["lojas"] = lojas["grupo"].value_counts()
for g, parte in lojas.groupby("grupo"): print(f"Grupo {g}:", parte.index.tolist())
perfil

# %% [markdown]
# **Dê um nome e uma política de estoque a cada grupo:**
#
# > 1. 
# > 2. 
# > 3. 
#
# ### 4. A ligação muda o resultado?

# %%
k = 3                                                # Altere aqui
for metodo in ["single", "complete", "average", "ward"]:
    g = fcluster(linkage(Z, metodo), t=k, criterion="maxclust")
    print(f"{metodo:9s} lojas por grupo: {np.sort(np.bincount(g)[1:])}")

# %% [markdown]
# ## Nível 3 – Desafio
# ### 5. Agora com 300 clientes
# Repita com os clientes. Que ligação dá grupos que servem para uma campanha?

# %%
clientes = pd.read_csv("clientes_rfv.csv").set_index("cliente")
Zc = StandardScaler().fit_transform(clientes)
for metodo in ["single", "complete", "average", "ward"]:
    g = fcluster(linkage(Zc, metodo), t=4, criterion="maxclust")
    print(f"{metodo:9s} clientes por grupo: {np.sort(np.bincount(g)[1:])}")

# %% [markdown]
# ### 6. O hierárquico e o K-Means concordam?
# Quando dois métodos diferentes chegam aos mesmos grupos, a evidência fica mais forte.

# %%
from sklearn.cluster import KMeans
km = KMeans(4, n_init=10, random_state=42).fit_predict(Zc)
pd.crosstab(pd.Series(fcluster(linkage(Zc, "ward"), 4, "maxclust"), name="Ward"), pd.Series(km, name="K-Means"))

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 1:** 1, 2, 5 e 6, como na conta à mão.
# - **Item 2:** até 2,1, as uniões são suaves. Depois, a altura pula para 6,8 e para 13. Cortar entre 2,1 e 6,8 deixa **três** grupos; entre 6,8 e 13, **dois**. O segundo salto é até um pouco maior. O desempate vem do negócio: centro e bairro vendem coisas diferentes em dias diferentes e pedem listas próprias. Por isso, ficamos com três.
# - **Item 3:** com três grupos: praia (muita bebida e item de praia, metade das vendas no fim de semana), centro (vende durante a semana) e bairro (alimentos e limpeza). Com dois, **centro e bairro** se juntam (16 lojas), e a praia fica sozinha (8).
# - **Item 4:** nas lojas, tanto faz: 7, 8 e 9 nas quatro ligações.
# - **Item 5:** nos clientes, a ligação simples isola **um** cliente e emenda 180 em um bloco. As outras três dão 45, 75, 90 e 90.
# - **Item 6:** concordam em todos os 300 clientes. Só o número do grupo muda, e ele não significa nada.
#
# </details>

# %% [markdown]
# ## Para o projeto
# 1. Poucos casos (lojas, municípios, produtos)? Desenhem a árvore antes de escolher K.
# 2. Registrem a ligação e a altura do corte. Sem isso, ninguém repete o resultado.
