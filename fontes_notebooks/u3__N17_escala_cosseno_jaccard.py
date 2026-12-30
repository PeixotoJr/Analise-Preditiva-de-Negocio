# %% [markdown]
# # N17 – Escala, cosseno, Jaccard e matrizes de distância
# **Análise Preditiva de Negócios · Aula 17 · em duplas**
#
# **Pergunta de negócio:** que municípios têm necessidades parecidas, e que cestas têm os mesmos itens?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivos: `municipios.csv` e `cestas.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. Oito municípios, oito indicadores
# Os municípios são fictícios. Para dados reais do Ceará, consulte IBGE e IPECE.

# %%
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

for arquivo in ["municipios.csv", "cestas.csv"]:
    if not os.path.exists(arquivo):      # no Colab, pede os arquivos da base
        from google.colab import files
        files.upload()

mun = pd.read_csv("municipios.csv").set_index("municipio")
escolhidos = ["M001", "M002", "M003", "M004", "M005", "M006", "M007", "M008"]     # Altere aqui: até M184
mun.loc[escolhidos]

# %% [markdown]
# ### 2. A matriz antes e depois de padronizar
# Cada quadro compara dois municípios. Escuro quer dizer perto.

# %%
from sklearn.metrics.pairwise import euclidean_distances
from sklearn.preprocessing import StandardScaler
bruta = pd.DataFrame(euclidean_distances(mun), mun.index, mun.index)
padronizada = pd.DataFrame(euclidean_distances(StandardScaler().fit_transform(mun)), mun.index, mun.index)

fig, eixos = plt.subplots(1, 2, figsize=(12, 5))
for eixo, (nome, m) in zip(eixos, {"Sem ajustar": bruta, "Padronizada": padronizada}.items()):
    parte = m.loc[escolhidos, escolhidos]
    eixo.imshow(parte, cmap="Blues_r"); eixo.set_title(nome)
    eixo.set_xticks(range(len(parte)), parte.columns, rotation=45); eixo.set_yticks(range(len(parte)), parte.index)
    for i in range(len(parte)):
        for j in range(len(parte)):
            v = parte.iloc[i, j]
            eixo.text(j, i, f"{v:.0f}" if v >= 20 else f"{v:.1f}", ha="center", va="center", fontsize=8, color="white" if v < parte.values.max() / 2 else "black")
plt.tight_layout(); plt.show()

# %% [markdown]
# ### 3. O que pesa na distância?

# %%
par = ["M001", "M002"]                               # Altere aqui: dois municípios

def pesos(tabela):
    d = (tabela.loc[par[0]] - tabela.loc[par[1]]) ** 2
    return 100 * d / d.sum()

z = (mun - mun.mean()) / mun.std()
pd.DataFrame({"Sem ajustar (%)": pesos(mun), "Padronizada (%)": pesos(z)}).round(1)

# %% [markdown]
# ## Nível 2 – Modificar
# ### 4. O vizinho muda?
# Escolha um município e compare as duas listas.

# %%
alvo = "M001"                                        # Altere aqui

listas = pd.DataFrame({n: m[alvo].drop(alvo).nsmallest(5).index for n, m in {"Sem ajustar": bruta, "Padronizada": padronizada}.items()})
print("Em comum nas duas listas:", len(set(listas.iloc[:, 0]) & set(listas.iloc[:, 1])), "de 5")
listas

# %% [markdown]
# ### 5. Tamanho ou perfil?
# Empregos por setor, em centenas. Mude a linha “Novo” e procure um município com o **mesmo perfil** e outro com o **mesmo tamanho**.

# %%
from sklearn.metrics.pairwise import cosine_similarity
cidades = pd.DataFrame({"agro": [10, 100, 45, 20], "industria": [5, 50, 30, 15], "servicos": [15, 150, 25, 85]},
                       index=["Serra", "Vale", "Sertão", "Praia"])
cidades.loc["Novo"] = [40, 30, 170]                  # Altere aqui: agro, indústria e serviços

pd.DataFrame({"distância": euclidean_distances(cidades)[-1], "cosseno": cosine_similarity(cidades)[-1]}, cidades.index).iloc[:-1].round(2)

# %% [markdown]
# ## Nível 3 – Desafio
# ### 6. Cestas parecidas
# Cada cesta é uma lista de itens: tem ou não tem. Use o Jaccard.

# %%
linhas = pd.read_csv("cestas.csv")
itens = linhas.groupby("cesta")["item"].apply(set)
minha = 1                                            # Altere aqui: número de uma cesta

jaccard = itens.apply(lambda c: len(c & itens[minha]) / len(c | itens[minha])).drop(minha)
print("Cesta", minha, ":", sorted(itens[minha]))
for n, j in jaccard.nlargest(3).items():
    print(f"Cesta {n}: Jaccard {j:.2f}", sorted(itens[n]))

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 3:** sem ajustar, a renda responde por 84% da distância entre M001 e M002, só porque é medida em reais. Padronizando, a internet passa a pesar mais (41%), e as outras voltam para a conta.
# - **Item 4:** para o M001, só 2 dos 5 vizinhos aparecem nas duas listas. Um programa que copiasse a política do “município mais parecido” copiaria de lugares diferentes.
# - **Item 5:** “Novo” é o dobro de Praia: cosseno de 1,00, com distância de 88,6. O mais próximo em tamanho é Vale (66,3). Mesmo perfil não quer dizer mesmo tamanho.
# - **Item 6:** a cesta 1 tem açúcar, café, leite e pão, e há outras idênticas (Jaccard de 1). O Jaccard ignora tudo o que falta nas duas.
#
# </details>

# %% [markdown]
# ## Para o projeto
# 1. Façam a tabela do item 3 com dois casos da base do grupo. Alguma variável decide quase sozinha?
# 2. Vocês querem comparar **tamanho**, **perfil** ou **presença**? A resposta aponta a medida.
