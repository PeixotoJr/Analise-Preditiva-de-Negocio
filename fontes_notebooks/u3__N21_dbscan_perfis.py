# %% [markdown]
# # N21 – DBSCAN, comparação e ficha do segmento
# **Análise Preditiva de Negócios · Aula 21 · em duplas**
#
# **Pergunta de negócio:** quantos pontos de apoio abrir para as entregas, e onde?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivo: `entregas.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. O mapa

# %%
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

arquivo = "entregas.csv"
if not os.path.exists(arquivo):          # no Colab, pede o arquivo da base
    from google.colab import files
    files.upload()

from sklearn.cluster import DBSCAN, KMeans
xy = pd.read_csv(arquivo)[["leste_km", "norte_km"]]  # as duas em km: não precisa padronizar
def mapa(grupos, titulo):
    plt.figure(figsize=(6, 4.6))
    for g in sorted(set(grupos)):
        p = xy[grupos == g]
        if g == -1: plt.scatter(p["leste_km"], p["norte_km"], marker="x", color="gray", label=f"Ruído ({len(p)})")
        else: plt.scatter(p["leste_km"], p["norte_km"], s=18, label=f"Grupo {g} ({len(p)})")
    plt.plot(0, 0, "k+", markersize=14); plt.xlabel("Leste (km)"); plt.ylabel("Norte (km)")
    plt.title(titulo); plt.legend(fontsize=8, loc="center left", bbox_to_anchor=(1, 0.5)); plt.tight_layout(); plt.show()
mapa(np.zeros(len(xy), int), "400 entregas de um mês (+ é o centro de distribuição)")

# %% [markdown]
# ### 2. Como escolher o raio
# Medimos a distância de cada entrega até a 5ª mais próxima, contando ela mesma. O raio bom fica no começo da subida.

# %%
from sklearn.neighbors import NearestNeighbors
d5 = np.sort(NearestNeighbors(n_neighbors=5).fit(xy).kneighbors(xy)[0][:, -1])
plt.plot(d5, linewidth=3); plt.axhline(1.0, color="darkorange", linestyle="--")
plt.xlabel("Entregas, da mais apertada à mais isolada"); plt.ylabel("Distância ao 5º ponto (km)"); plt.show()

# %% [markdown]
# ## Nível 2 – Modificar
# ### 3. O DBSCAN
# Execute com raio de 1 km. Depois use **0,6**. O que acontece com a orla?

# %%
raio = 1.0                                           # Altere aqui: agora 0.6
minimo = 5                                           # Altere aqui, se quiser

grupo = DBSCAN(eps=raio, min_samples=minimo).fit_predict(xy)
print("Grupos:", len(set(grupo) - {-1}), "| ruído:", (grupo == -1).sum())
mapa(grupo, f"DBSCAN: raio de {raio} km")

# %% [markdown]
# ### 4. O mesmo mapa com o K-Means

# %%
K = 3                                                # Altere aqui: agora 4
mapa(KMeans(K, n_init=10, random_state=42).fit_predict(xy), f"K-Means com K = {K}")

# %% [markdown]
# ### 5. Do grupo ao endereço
# Volte ao raio de **1 km** no item 3 e execute-o. A entrega central é a que tem a menor distância média até as outras do grupo.

# %%
from sklearn.metrics import pairwise_distances
linhas = []
for g in sorted(set(grupo) - {-1}):                  # -1 é ruído, e não grupo
    pontos = xy[grupo == g]
    d = pairwise_distances(pontos).mean(axis=0)
    ate_media = np.sqrt(((pontos - pontos.mean()) ** 2).sum(axis=1)).min()
    linhas.append({"grupo": g, "entregas": len(pontos), "leste da central": pontos.iloc[d.argmin()]["leste_km"], "norte da central": pontos.iloc[d.argmin()]["norte_km"],
                   "distância típica (km)": d.min(), "da média ao cliente mais próximo (km)": ate_media})
pd.DataFrame(linhas).set_index("grupo").round(1)

# %% [markdown]
# ### 6. A ficha de um grupo
# > **Nome:** 
# >
# > **Perfil** (duas diferenças em relação aos outros): 
# >
# > **Ação:** 
# >
# > **Como medir:** 
#
# ## Nível 3 – Desafio
# ### 7. Onde você abriria os pontos de apoio?
# Escolha os endereços e compare com a entrega saindo do centro de distribuição.

# %%
apoios = [(2.7, 8.4), (0.2, 3.7), (4.2, 0.6)]        # Altere aqui: (leste, norte) de cada ponto

d = pairwise_distances(xy, np.array(apoios))
print("Do centro de distribuição:", np.sqrt((xy ** 2).sum(axis=1)).mean().round(1), "km por entrega")
print("Do apoio mais próximo:   ", d.min(axis=1).mean().round(1), "km por entrega")
print("Entregas por apoio:", np.bincount(d.argmin(axis=1), minlength=len(apoios)).tolist())

# %% [markdown]
# ### 8. Sem escolher o raio: HDBSCAN (complementar)

# %%
from sklearn.cluster import HDBSCAN
tamanho_minimo = 20                                  # Altere aqui
g = HDBSCAN(min_cluster_size=tamanho_minimo, copy=True).fit_predict(xy)
pd.Series(g).value_counts().sort_index().rename({-1: "ruído"})

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 3:** com 1 km, são 3 grupos (176, 116 e 92 entregas) e 16 casos isolados. Com 0,6 km, a orla se quebra em pedaços: são 7 grupos no total, e o ruído sobe para 42.
# - **Item 4:** com K = 3, o K-Means corta a orla em duas e junta os dois bairros. Ele procura grupos arredondados e não deixa ninguém de fora.
# - **Item 5:** nos bairros, a média quase coincide com uma entrega. Na orla, a média cai fora da faixa, a 1,7 km do cliente mais próximo. Por isso, use a entrega central.
# - **Item 7:** com um apoio por grupo, a distância média cai de 6,3 para 2,5 km. Com um segundo ponto na orla, por exemplo em (−5,5; 7,5), cai para 1,9 km. O algoritmo achou três regiões; abrir quatro pontos é decisão do gestor, que ainda precisa ver aluguel e trânsito.
# - **Item 8:** quase o mesmo resultado: 172, 116 e 92 entregas, com 20 isoladas.
#
# </details>

# %% [markdown]
# ## Para o projeto
# 1. O DBSCAN é bom para mapas e para achar casos isolados. Com muitas variáveis, ele sofre: tudo fica longe de tudo.
# 2. Tragam a primeira **ficha de segmento** para o acompanhamento.
