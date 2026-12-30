# %% [markdown]
# # N02 – Primeiro contato com Python
# **Análise Preditiva de Negócios · Aula 2 · em duplas · cerca de 10 minutos em sala e 20 em casa**
#
# **Pergunta de negócio:** quem são os clientes da Rede Aroeira, e quais deles estão sumidos?
#
# Você não precisa saber programar. O código vem pronto. Só mexa nas linhas marcadas com **Altere aqui**.
#
# 1. Clique em uma célula cinza e aperte **Shift + Enter** para executar.
# 2. Execute **na ordem**, de cima para baixo.
# 3. Deu erro? Leia a **última linha** da mensagem. Quase sempre é nome de arquivo ou de coluna.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. Abrir a base
# Execute a célula abaixo. Se o Colab pedir o arquivo **clientes_rfv.csv**, clique em *Escolher arquivos* e selecione-o. Ele está no portal da disciplina.

# %%
import os
import pandas as pd                      # biblioteca para trabalhar com tabelas
import matplotlib.pyplot as plt          # biblioteca para fazer gráficos

arquivo = "clientes_rfv.csv"
if not os.path.exists(arquivo):          # se o arquivo ainda não está aqui, pede para enviar
    from google.colab import files
    files.upload()

base = pd.read_csv(arquivo)
print("Linhas e colunas:", base.shape)
base.head(3)

# %% [markdown]
# **Complete:** nesta base, cada linha representa ________________.
#
# | Coluna | O que significa |
# |---|---|
# | `cliente` | Código do cliente, sem nome nem telefone |
# | `recencia_dias` | Há quantos dias foi a última compra |
# | `compras_ano` | Quantas compras fez no ano |
# | `valor_ano` | Quanto gastou no ano, em reais |

# %% [markdown]
# ### 2. Resumir
# O Python usa **ponto** para os decimais: `1885.8` é R$ 1.885,80. Na tabela, `50%` é a **mediana**: metade dos clientes fica abaixo dela.

# %%
base.describe().round(1)

# %% [markdown]
# **Escreva duas frases sobre os clientes** (clique duas vezes aqui para editar):
#
# 1. 
# 2. 

# %% [markdown]
# ## Nível 2 – Modificar
# ### 3. Um gráfico, uma pergunta
# Execute uma vez. Depois troque a coluna para `"valor_ano"`, ajuste o título e execute de novo.

# %%
coluna = "recencia_dias"                 # Altere aqui: "recencia_dias", "compras_ano" ou "valor_ano"
titulo = "Quem está sumido?"             # Altere aqui: a pergunta que o gráfico responde

plt.hist(base[coluna], bins=10, edgecolor="white")
plt.xlabel(coluna)
plt.ylabel("Clientes")
plt.title(titulo)
plt.show()

# %% [markdown]
# ### 4. Contar com uma condição
# `base["valor_ano"] > 1000` pergunta a cada cliente se ele gasta mais de R$ 1.000. O `.sum()` conta quantos responderam sim.
#
# Descubra quantos clientes gastam **mais de R$ 4.000** por ano.

# %%
limite = 1000                            # Altere aqui

quantos = (base["valor_ano"] > limite).sum()
print(f"{quantos} clientes gastam mais de R$ {limite} por ano ({quantos / len(base):.0%} do total)")

# %% [markdown]
# ### 5. Duas condições ao mesmo tempo
# Quem a equipe deveria procurar primeiro? Talvez quem **gastava bem** e **sumiu**. O sinal `&` quer dizer "e".

# %%
dias = 90                                # Altere aqui
valor = 2000                             # Altere aqui

procurar = base[(base["recencia_dias"] > dias) & (base["valor_ano"] > valor)]
print(len(procurar), "clientes para procurar")
procurar.sort_values("valor_ano", ascending=False).head(5)

# %% [markdown]
# ### 6. Confira os seus números
# Digite as respostas no lugar de `None` e execute.

# %%
clientes_acima_de_4000 = None            # Altere aqui (item 4)
sumidos_ha_mais_de_90_dias = None        # Altere aqui (use a ideia do item 4 com recencia_dias)

certas = {"clientes_acima_de_4000": (base["valor_ano"] > 4000).sum(), "sumidos_ha_mais_de_90_dias": (base["recencia_dias"] > 90).sum()}
for nome, certa in certas.items():
    r = globals()[nome]
    print(f"{nome}: {'falta responder' if r is None else 'certo' if r == certa else 'confira de novo'}")

# %% [markdown]
# ## Nível 3 – Desafio
# Crie uma coluna com o **gasto médio por compra** e descubra: quem compra mais vezes também gasta mais em cada compra?

# %%
base["gasto_por_compra"] = base["valor_ano"] / base["compras_ano"]

plt.scatter(base["compras_ano"], base["gasto_por_compra"], alpha=0.5)
plt.xlabel("Compras no ano")
plt.ylabel("Gasto médio por compra (R$)")
plt.title("Quem compra mais gasta mais por compra?")
plt.show()
print("Correlação (perto de 0 = sem relação em linha reta):", round(base["compras_ano"].corr(base["gasto_por_compra"]), 2))

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Linha:** um cliente.
# - **Frases possíveis:** metade dos clientes comprou há até 71 dias; o maior gasto (R$ 6.682) é mais que o triplo da média (R$ 1.886).
# - **Item 4:** 43 clientes gastam mais de R$ 4.000 por ano.
# - **Item 5:** 32 clientes gastavam mais de R$ 2.000 e estão há mais de 90 dias sem comprar.
# - **Item 6:** 43 e 132.
# - **Desafio:** **não**. A correlação entre as duas medidas é praticamente zero (−0,01). Mas olhe o gráfico: os pontos formam **nuvens separadas**, sinal de que há tipos diferentes de cliente. Vamos encontrá-los na Unidade III.
#
# </details>

# %% [markdown]
# ## Para o projeto
# 1. Que decisão a equipe da Rede Aroeira poderia tomar com a lista do item 5? Quem a tomaria, e quando?
# 2. Nas três ideias do seu grupo, o que seria **uma linha** da base?
#
# **Para entregar:** no menu *Arquivo*, baixe o notebook executado (`.ipynb`) e envie no canal da disciplina.
