# %% [markdown]
# # N22 – PCA: variância e componentes
# **Análise Preditiva de Negócios · Aula 22 · em duplas**
#
# **Pergunta de negócio:** oito indicadores municipais podem virar poucos índices, sem perder o principal?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivo: `municipios.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. Quais colunas contam a mesma história?
# Os municípios são fictícios. Escuro quer dizer correlação forte.

# %%
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

arquivo = "municipios.csv"
if not os.path.exists(arquivo):          # no Colab, pede o arquivo da base
    from google.colab import files
    files.upload()

from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
mun = pd.read_csv(arquivo).set_index("municipio")
c = mun.corr()
plt.figure(figsize=(6, 5)); plt.imshow(c, cmap="Blues", vmin=0, vmax=1)
plt.xticks(range(len(c)), c.columns, rotation=60, ha="right"); plt.yticks(range(len(c)), c.index)
for i in range(len(c)):
    for j in range(len(c)):
        plt.text(j, i, f"{c.iloc[i, j]:.2f}", ha="center", va="center", fontsize=8, color="white" if c.iloc[i, j] > 0.5 else "black")
plt.title("Correlação entre os indicadores"); plt.tight_layout(); plt.show()

# %% [markdown]
# ### 2. Girar o eixo
# Cada ângulo cria uma nota nova com dois indicadores. Procuramos a nota que mais varia.

# %%
horizontal, vertical = "renda_media", "anos_estudo"   # Altere aqui: depois troque "anos_estudo" por "populacao_mil"

z = (mun - mun.mean()) / mun.std(ddof=0)
angulos = np.arange(0, 181, 5)
variancia = [(np.cos(np.radians(a)) * z[horizontal] + np.sin(np.radians(a)) * z[vertical]).var(ddof=0) for a in angulos]
melhor = int(np.argmax(variancia))
plt.plot(angulos, variancia, linewidth=3); plt.axvline(angulos[melhor], color="darkorange", linestyle="--")
plt.xlabel("Ângulo do eixo (graus)"); plt.ylabel("Variância da nota"); plt.ylim(0, 2.05); plt.show()
print(f"Correlação: {z[horizontal].corr(z[vertical]):.2f}")
print(f"Melhor ângulo: {angulos[melhor]} graus | variância {variancia[melhor]:.2f} de 2 ({50 * variancia[melhor]:.0f}%)")

# %% [markdown]
# ## Nível 2 – Modificar
# ### 3. O PCA com todos os indicadores
# Execute com a lista vazia. Depois retire `"renda_media"` e compare: a receita do 1º componente muda muito?

# %%
retirar = []                                         # Altere aqui: agora ["renda_media"]

dados = mun.drop(columns=retirar)
pca = PCA().fit(StandardScaler().fit_transform(dados))
tabela = pd.DataFrame({"autovalor": pca.explained_variance_, "explica (%)": 100 * pca.explained_variance_ratio_,
                       "acumulado (%)": 100 * pca.explained_variance_ratio_.cumsum()}, index=range(1, dados.shape[1] + 1))
print(tabela.round(2))
receita = pd.DataFrame(pca.components_[:3].T, index=dados.columns, columns=["1º", "2º", "3º"])
(receita * np.where(receita.sum() < 0, -1, 1)).round(2)         # o sinal é arbitrário: deixamos a maioria positiva

# %% [markdown]
# **Quantos componentes guardar?** Escreva a decisão e a perda:
#
# > Guardamos ____ componentes, que explicam ____% da variação. Perdemos ____%.
#
# ### 4. O que acontece sem padronizar?

# %%
sem_escala = PCA().fit(mun)
print("Sem padronizar, o 1º explica", round(100 * sem_escala.explained_variance_ratio_[0], 1), "%")
pd.DataFrame({"variância da coluna": mun.var(), "receita do 1º": np.abs(sem_escala.components_[0])}).round(2)

# %% [markdown]
# ## Nível 3 – Desafio
# ### 5. Quanto se perde de verdade?
# Guardamos só alguns componentes e tentamos reconstruir as oito colunas. Qual indicador sofre mais?

# %%
guardar = 2                                          # Altere aqui: 1, 2 ou 3

escala = StandardScaler().fit(mun)
Z = escala.transform(mun)
p = PCA(guardar).fit(Z)
volta = p.inverse_transform(p.transform(Z))
pd.Series(100 * (1 - ((Z - volta) ** 2).mean(axis=0)), index=mun.columns).round(0).rename("% da variação preservada")

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 1:** há dois blocos: renda, estudo, internet e saneamento (0,75 a 0,87) e população, empresas e frota (0,90 ou mais). Leitos de turismo fica sozinha. São oito colunas e cerca de três histórias.
# - **Item 2:** com renda e estudo, 45 graus guardam 93%. Com renda e população, a correlação é de −0,01, e o melhor ângulo guarda só 51%: não vale juntar.
# - **Item 3:** três componentes guardam 91%. Sem a renda, três ainda guardam 92%, mas a receita do 1º **muda bastante**: população, empresas e frota passam a ter as maiores cargas (0,43 a 0,50), e estudo cai de 0,46 para 0,34. O bloco de desenvolvimento perdeu um membro, e o porte assumiu a frente. Os nomes dados antes deixam de servir.
# - **Item 4:** empresas (0,87) e renda (0,49) mandam no 1º componente só porque têm números grandes.
# - **Item 5:** com dois componentes, quase tudo se preserva, menos **leitos de turismo: 1%**. O total de 79% parecia bom e escondia uma coluna inteira perdida. Com três, ela volta a 100%.
#
# </details>

# %% [markdown]
# ## Para o projeto
# 1. Façam a correlação entre as variáveis do grupo. Há blocos que contam a mesma história?
# 2. Com poucas variáveis, e todas diferentes, **não** usem PCA. Escrevam o motivo: isso também é resultado.
