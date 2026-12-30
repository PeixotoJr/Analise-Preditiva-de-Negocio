# %% [markdown]
# # N16 – Distâncias e clientes parecidos
# **Análise Preditiva de Negócios · Aula 16 · em duplas**
#
# **Pergunta de negócio:** que clientes se parecem com os melhores e merecem o mesmo convite?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivo: `clientes_rfv.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. Quatro réguas para os mesmos dois clientes
# Compras por mês e cupons usados. Mude os pontos e confira com a conta feita à mão.

# %%
from scipy.spatial.distance import chebyshev, cityblock, euclidean, minkowski
a = [1, 2]                                           # Altere aqui: cliente A
b = [4, 6]                                           # Altere aqui: cliente B
print("Manhattan:", cityblock(a, b))
print("Euclidiana:", round(euclidean(a, b), 2))
print("Minkowski (p = 3):", round(minkowski(a, b, 3), 2))
print("Chebyshev:", chebyshev(a, b))

# %% [markdown]
# ### 2. A mesma régua para as três variáveis
# A recência está em dias, as compras em quantidade e o valor em reais. Padronizamos antes de medir.

# %%
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

arquivo = "clientes_rfv.csv"
if not os.path.exists(arquivo):          # no Colab, pede o arquivo da base
    from google.colab import files
    files.upload()

rfv = pd.read_csv(arquivo).set_index("cliente")
z = (rfv - rfv.mean()) / rfv.std()                   # média 0 e desvio 1
print(rfv.describe().loc[["mean", "std", "min", "max"]].round(1))

# %% [markdown]
# ## Nível 2 – Modificar
# ### 3. Quem se parece com este cliente?
# Execute com `C125`, o que mais gasta. Depois:
#
# 1. escolha **outro cliente**;
# 2. troque a medida para `"manhattan"`. A lista muda?

# %%
escolhido = "C125"                                   # Altere aqui: de C001 a C300
medida = "euclidean"                                 # Altere aqui: "manhattan" ou "chebyshev"
quantos = 5                                          # Altere aqui

from sklearn.neighbors import NearestNeighbors
def parecidos(tabela, quem, medida, n):
    busca = NearestNeighbors(n_neighbors=n + 1, metric=medida).fit(tabela.values)
    dist, pos = busca.kneighbors(tabela.loc[[quem]].values)
    return rfv.iloc[pos[0]].assign(distancia=dist[0].round(2))

parecidos(z, escolhido, medida, quantos)

# %% [markdown]
# ### 4. As três medidas, lado a lado

# %%
pd.DataFrame({m: parecidos(z, escolhido, m, quantos).index[1:] for m in ["euclidean", "manhattan", "chebyshev"]},
             index=[f"{i}º" for i in range(1, quantos + 1)])

# %% [markdown]
# ### 5. E se ninguém tivesse padronizado?

# %%
print("Com padronização:", parecidos(z, escolhido, medida, quantos).index[1:].tolist())
print("Sem padronização:", parecidos(rfv, escolhido, medida, quantos).index[1:].tolist())

# %% [markdown]
# ## Nível 3 – Desafio
# ### 6. Dar mais peso ao que importa
# Para uma campanha de retorno, a recência pode importar mais. Mude os pesos e veja quem entra na lista.

# %%
pesos = {"recencia_dias": 3, "compras_ano": 1, "valor_ano": 1}      # Altere aqui

com_peso = z * pd.Series(pesos)
parecidos(com_peso, escolhido, "euclidean", quantos)

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 1:** 7; 5; 4,5 e 4. A de Manhattan é sempre a maior, e a de Chebyshev, a menor.
# - **Item 3:** para o C125, a lista é C094, C041, C049, C093 e C026. Com Manhattan, os cinco nomes e a ordem são os mesmos; só os valores mudam. Para outros clientes, pode mudar: para o C005, Manhattan inclui o C117 e deixa o C151 de fora.
# - **Item 4:** a de Chebyshev troca o C093 pelo C066. Ela só olha a maior diferença.
# - **Item 5:** para o C005, sem padronizar, só um dos cinco nomes se repete. Os outros foram escolhidos quase só pelo gasto parecido.
# - **Item 6:** com peso 3 na recência, o C207 entra no lugar do C026, que está há 24 dias sem comprar. Não existe peso certo: ele traduz o que a campanha precisa. Registre o motivo.
#
# </details>

# %% [markdown]
# ## Para o projeto
# 1. Que variáveis do grupo podem entrar na distância? Risque códigos, nomes e telefones.
# 2. Escolham uma medida e escrevam o motivo em uma frase. Essa escolha entra no capítulo 4 do relatório.
