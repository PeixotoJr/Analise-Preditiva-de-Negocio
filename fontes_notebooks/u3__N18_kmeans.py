# %% [markdown]
# # N18 – K-Means: do grupo à ação
# **Análise Preditiva de Negócios · Aula 18 · em duplas**
#
# **Pergunta de negócio:** como dividir 300 clientes em grupos que mereçam campanhas diferentes?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivo: `clientes_rfv.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. Padronizar e olhar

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
from sklearn.preprocessing import StandardScaler
base = pd.read_csv(arquivo)
colunas = ["recencia_dias", "compras_ano", "valor_ano"]        # o código do cliente fica de fora
Z = StandardScaler().fit_transform(base[colunas])
plt.scatter(base["recencia_dias"], base["valor_ano"], alpha=0.6)
plt.xlabel("Dias sem comprar"); plt.ylabel("Valor por ano (R$)"); plt.title("Quantos perfis você vê?"); plt.show()

# %% [markdown]
# ## Nível 2 – Modificar
# ### 2. O K-Means
# Execute com K = 4. Depois use **3** e **5** e execute os itens 2 e 3 de novo. Algum grupo mistura perfis?

# %%
K = 4                                                # Altere aqui: 3, 4 ou 5

modelo = KMeans(n_clusters=K, n_init=10, random_state=42).fit(Z)
base["grupo"] = modelo.labels_
perfil = base.groupby("grupo")[colunas].mean()
perfil["clientes"] = base["grupo"].value_counts()
perfil["% da receita"] = 100 * base.groupby("grupo")["valor_ano"].sum() / base["valor_ano"].sum()
print("Inércia:", round(modelo.inertia_, 1))
perfil.round(1)

# %% [markdown]
# ### 3. Ver os grupos

# %%
for g, parte in base.groupby("grupo"):
    plt.scatter(parte["recencia_dias"], parte["valor_ano"], alpha=0.7, label=f"Grupo {g}")
plt.xlabel("Dias sem comprar"); plt.ylabel("Valor por ano (R$)"); plt.legend(); plt.title(f"K-Means com K = {K}"); plt.show()

# %% [markdown]
# ### 4. Dê um nome e uma ação
# Volte para **K = 4**, execute os itens 2 e 3 e preencha. O número do grupo é só um nome: compare as linhas com a média geral.

# %%
# Altere aqui: escreva o nome e a ação de cada grupo
fichas = {0: ("nome", "ação"),
          1: ("nome", "ação"),
          2: ("nome", "ação"),
          3: ("nome", "ação")}

print("Média geral:", base[colunas].mean().round(1).to_dict())
tabela = perfil.round(0).astype(int)
tabela["nome"] = [fichas.get(g, ("", ""))[0] for g in tabela.index]
tabela["ação"] = [fichas.get(g, ("", ""))[1] for g in tabela.index]
tabela

# %% [markdown]
# **Frase da entrega:**
#
# > Escolhemos K = ____ porque ____.
#
# ## Nível 3 – Desafio
# ### 5. A sorte do início
# Com um único início sorteado, o K-Means pode parar em uma divisão ruim. Quantas vezes isso acontece em 100 tentativas?

# %%
finais = [KMeans(4, init="random", n_init=1, random_state=s).fit(Z).inertia_ for s in range(100)]
melhor = min(finais)
ruins = [j for j in finais if j > 1.05 * melhor]
print(f"Melhor inércia: {melhor:.1f} | tentativas que pararam mal: {len(ruins)} de 100 | a pior: {max(finais):.1f}")

# %% [markdown]
# ### 6. Sem padronizar
# Os grupos do item 2 (colunas) e os grupos feitos sem padronizar (linhas). Eles contam a mesma história?

# %%
bruto = KMeans(K, n_init=10, random_state=42).fit_predict(base[colunas])
pd.crosstab(pd.Series(bruto, name="sem padronizar"), base["grupo"])

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 2:** com **K = 3**, um grupo de 165 clientes junta quem gasta cerca de R$ 1.850 e sumiu com quem gasta R$ 340. Com **K = 5**, os clientes que compram sempre se dividem em dois (9 e 14 compras por ano), e os dois receberiam a mesma ação. Com **K = 4**, cada grupo pede uma ação própria.
# - **Item 4, uma resposta possível:** 0 = Em risco (192 dias sem comprar), oferta de retorno; 1 = Fiéis, programa de pontos; 2 = Campeões (15% dos clientes e 41% da receita), atendimento especial; 3 = Ocasionais, mensagem automática.
# - **Item 5:** 26 das 100 tentativas pararam em uma divisão ruim, com inércia de até 288, contra 98. Por isso se usa `n_init=10`.
# - **Item 6:** não. Sem padronizar, os grupos viram faixas de valor: um deles junta 33 fiéis com 35 em risco, e outro, 56 com 39. Quem está indo embora receberia a mesma mensagem de quem compra todo mês.
#
# </details>

# %% [markdown]
# ## Para o projeto
# 1. Sem alvo para prever e com variáveis numéricas? O K-Means pode servir. Caso contrário, não force.
# 2. Cada grupo precisa de nome, perfil e **uma ação que só faça sentido ali**. Se dois grupos recebem a mesma ação, junte-os.
