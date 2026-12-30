# %% [markdown]
# # N23 – PCA: dar nome e mostrar
# **Análise Preditiva de Negócios · Aula 23 · em duplas**
#
# **Pergunta de negócio:** como mostrar 184 municípios e 300 clientes em um gráfico que o gestor entenda?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivos: `municipios.csv` e `clientes_rfv.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. Onde a encosta acaba

# %%
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

for arquivo in ["municipios.csv", "clientes_rfv.csv"]:
    if not os.path.exists(arquivo):      # no Colab, pede os arquivos da base
        from google.colab import files
        files.upload()

from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
mun = pd.read_csv("municipios.csv").set_index("municipio")
Z = StandardScaler().fit_transform(mun)
autovalores = PCA().fit(Z).explained_variance_
plt.plot(range(1, 9), autovalores, marker="o", linewidth=3); plt.axhline(1, color="darkorange", linestyle="--")
plt.xlabel("Componente"); plt.ylabel("Autovalor"); plt.title("Scree plot: pare antes do cascalho"); plt.show()

# %% [markdown]
# ### 2. As cargas são a receita

# %%
def orientar(p):                                     # o sinal é arbitrário: deixamos a soma das cargas positiva
    p.components_ *= np.where(p.components_.sum(axis=1) < 0, -1, 1)[:, None]
    return p

pca = orientar(PCA(n_components=3).fit(Z))
cargas = pd.DataFrame(pca.components_.T, index=mun.columns, columns=["PC1", "PC2", "PC3"])
cargas.round(2)

# %% [markdown]
# ## Nível 2 – Modificar
# ### 3. Dê um nome a cada componente
# Olhe as cargas grandes, positivas ou negativas, e ignore as perto de zero.

# %%
nomes = ["PC1", "PC2", "PC3"]                        # Altere aqui: os nomes que você daria

notas = pd.DataFrame(pca.transform(Z), index=mun.index, columns=nomes)
plt.figure(figsize=(7, 5)); plt.scatter(notas.iloc[:, 0], notas.iloc[:, 1], alpha=0.6)
plt.axhline(0, color="gray"); plt.axvline(0, color="gray")
for m in notas.iloc[:, 0].nlargest(2).index.union(notas.iloc[:, 1].nlargest(2).index): plt.annotate(m, notas.loc[m].iloc[:2])
plt.xlabel(nomes[0]); plt.ylabel(nomes[1])
plt.title(f"Os dois eixos guardam {100 * pca.explained_variance_ratio_[:2].sum():.0f}% da variação"); plt.show()

# %% [markdown]
# ### 4. Conferir com os extremos e com o meio
# O nome só vale se os municípios das pontas combinarem com ele. E quem está mais perto do zero nos dois eixos?

# %%
eixo = 0                                             # Altere aqui: 0, 1 ou 2

pontas = notas.iloc[:, eixo].sort_values().index[[0, 1, -2, -1]]
print("Pontas do eixo", nomes[eixo]); print(mun.loc[pontas].join(notas.iloc[:, [eixo]]).round(1).to_string())
meio = (notas.iloc[:, :2] ** 2).sum(axis=1).idxmin()
print("\nMais perto do zero nos dois primeiros eixos:", meio)
pd.DataFrame({meio: mun.loc[meio], "média": mun.mean()}).round(1)

# %% [markdown]
# ### 5. Os segmentos de clientes em 2D
# Os quatro grupos do K-Means, com três variáveis resumidas em duas. **Dê nome aos dois eixos.**

# %%
eixos = ["PC1", "PC2"]                               # Altere aqui: os nomes dos eixos

rfv = pd.read_csv("clientes_rfv.csv").set_index("cliente")
Zr = StandardScaler().fit_transform(rfv)
grupo = KMeans(4, n_init=10, random_state=42).fit_predict(Zr)
p2 = orientar(PCA(n_components=2).fit(Zr)); xy = p2.transform(Zr)
print(pd.DataFrame(p2.components_.T, index=rfv.columns, columns=eixos).round(2))
for g in range(4): plt.scatter(xy[grupo == g, 0], xy[grupo == g, 1], alpha=0.7, label=f"Grupo {g}")
plt.xlabel(eixos[0]); plt.ylabel(eixos[1]); plt.legend()
plt.title(f"Guarda {100 * p2.explained_variance_ratio_.sum():.0f}% da variação"); plt.show()

# %% [markdown]
# ## Nível 3 – Desafio
# ### 6. PCA antes de agrupar: muda alguma coisa?

# %%
from sklearn.metrics import adjusted_rand_score
n = 2                                                # Altere aqui: 1 ou 2
com_pca = KMeans(4, n_init=10, random_state=42).fit_predict(PCA(n).fit_transform(Zr))
print("Concordância com os grupos originais (1 = iguais):", round(adjusted_rand_score(grupo, com_pca), 2))
pd.crosstab(pd.Series(com_pca, name=f"com {n} componente(s)"), pd.Series(grupo, name="original"))

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 1:** três. Do quarto em diante, os autovalores são de 0,27 para baixo: cascalho.
# - **Item 3, nomes possíveis:** PC1, desenvolvimento (renda, estudo, internet e saneamento); PC2, porte (população, empresas e frota); PC3, turismo (só os leitos).
# - **Item 4:** M061 (renda de R$ 2.588 e 11,3 anos de estudo) e M181 (R$ 549 e 4,8 anos) confirmam o nome do PC1. No PC3, destaca-se o M092, com 1.171 leitos. O **M118** é o mais perto do zero: nos dois eixos, ele se parece com a média. Mas tem 262 leitos, contra 117 na média. Essa diferença está no terceiro eixo e não aparece no gráfico.
# - **Item 5, nomes possíveis:** PC1, relacionamento (compra muito, gasta muito e veio há pouco); PC2, ausência (dias sem comprar).
# - **Item 6:** com dois componentes, os grupos são idênticos. Com um só, a concordância cai para 0,72: parte de “Em risco” se mistura com outros grupos. Com três variáveis bem escolhidas, o PCA não era necessário. Serviu para mostrar.
#
# </details>

# %% [markdown]
# ## Para o projeto
# 1. Muitas variáveis? Mostrem a base em 2D, com **nome nos eixos** e o quanto eles guardam.
# 2. As regras para o gestor continuam em reais, dias e quantidades. Ninguém decide com “PC1 maior que 2”.
