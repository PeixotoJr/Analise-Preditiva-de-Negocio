# %% [markdown]
# # N26 – Regras de associação com Apriori
# **Análise Preditiva de Negócios · Aula 26 · em duplas**
#
# **Pergunta de negócio:** que produtos saem juntos, e que decisão isso muda na loja?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivo: `cestas.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. Uma linha por cesta, uma coluna por item

# %%
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

arquivo = "cestas.csv"
if not os.path.exists(arquivo):          # no Colab, pede o arquivo da base
    from google.colab import files
    files.upload()
import warnings; warnings.filterwarnings("ignore")
try:
    from mlxtend.frequent_patterns import apriori, association_rules
except ImportError:
    print("Falta a biblioteca. Em uma célula nova, execute: !pip install mlxtend")

linhas = pd.read_csv(arquivo)
cestas = pd.crosstab(linhas["cesta"], linhas["item"]).astype(bool)
print(cestas.shape[0], "cestas e", cestas.shape[1], "itens")
cestas.mean().sort_values(ascending=False).round(2).rename("em que fração das cestas aparece")

# %% [markdown]
# ### 2. A conta de uma regra, sem biblioteca

# %%
se, entao = "pão", "café"                            # Altere aqui: dois itens da lista

juntos = (cestas[se] & cestas[entao]).mean()
confianca = juntos / cestas[se].mean()
print(f"{se} -> {entao}: suporte={juntos:.2f}  confiança={confianca:.2f}  lift={confianca / cestas[entao].mean():.2f}")

# %% [markdown]
# ## Nível 2 – Modificar
# ### 3. Todas as regras
# Execute com suporte de 0,05. Depois suba para **0,10**. Que regras somem?

# %%
suporte_minimo = 0.05                                # Altere aqui: agora 0.10
confianca_minima = 0.4                               # Altere aqui, se quiser

def achar_regras(cestas, suporte, confianca):
    r = association_rules(apriori(cestas, min_support=suporte, use_colnames=True), metric="confidence", min_threshold=confianca)
    r["se"] = r["antecedents"].map(lambda s: " + ".join(sorted(s))); r["então"] = r["consequents"].map(lambda s: " + ".join(sorted(s)))
    r["itens à esquerda"] = r["antecedents"].str.len(); r["itens à direita"] = r["consequents"].str.len()
    return r

regras = achar_regras(cestas, suporte_minimo, confianca_minima)
um = regras[(regras["itens à esquerda"] == 1) & (regras["itens à direita"] == 1)]
cols = ["se", "então", "support", "confidence", "lift"]
print(len(regras), "regras no total,", len(um), "de um item para um item")
um[cols].sort_values(["lift", "se"], ascending=[False, True]).head(12).round(2)

# %% [markdown]
# ### 4. A armadilha da confiança
# As regras com maior confiança. Compare com o lift.

# %%
um[cols].sort_values("confidence", ascending=False).head(6).round(2)

# %% [markdown]
# ### 5. Dois itens do lado esquerdo
# Volte ao suporte de 0,05 no item 3 e execute-o. A última coluna mostra o lift da melhor regra com **um** só dos dois itens. O segundo item acrescenta algo?

# %%
lift_minimo = 2                                      # Altere aqui

dois = regras[(regras["itens à esquerda"] == 2) & (regras["itens à direita"] == 1) & (regras["lift"] >= lift_minimo)].copy()
def lift(a, b): return (cestas[a] & cestas[b]).mean() / cestas[a].mean() / cestas[b].mean()
dois["lift com um item"] = [max(lift(i, min(b)) for i in a) for a, b in zip(dois["antecedents"], dois["consequents"])]
dois[cols + ["lift com um item"]].sort_values("lift", ascending=False).round(2)

# %% [markdown]
# **Escolha duas regras e preencha:**
#
# > **Regra 1:** ____ → ____ (lift ____). **Ação:** ____ **Risco:** ____
# >
# > **Regra 2:** ____ → ____ (lift ____). **Ação:** ____ **Risco:** ____
#
# ## Nível 3 – Desafio
# ### 6. Padrão ou sorte?
# Embaralhamos cada item entre as cestas: toda ligação some. Com poucas cestas, ainda aparecem regras “fortes”?

# %%
quantas = 100                                        # Altere aqui: 50, 100, 300 ou 1000

sorteio = np.random.default_rng(1)
parte = cestas.iloc[:quantas]
contagem = []
for i in range(20):                                  # 20 embaralhamentos
    mist = parte.apply(lambda c: sorteio.permutation(c.values))
    r = achar_regras(mist, max(0.02, 2 / quantas), 0)
    contagem.append(((r["itens à esquerda"] == 1) & (r["itens à direita"] == 1) & (r["lift"] >= 1.5)).sum())
print(f"Com {quantas} cestas embaralhadas: em média, {np.mean(contagem):.1f} regras com lift de 1,5 ou mais, sem existir ligação nenhuma")

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 3:** com 0,10, somem fralda com lenço umedecido, carvão com carne e carvão com cerveja. São compras de ocasião: pouco frequentes, mas com os maiores lifts. Um mínimo alto demais esconde justamente elas.
# - **Item 4:** cinco das seis regras com maior confiança terminam em leite, com lift abaixo de 1. O leite está em 78% das cestas e aparece com qualquer coisa.
# - **Item 5:** cerveja + carne → carvão tem lift de 5,97, contra 3,78 com um item só: o segundo item acrescenta muito. É o churrasco. Já em feijão + leite → arroz, o leite não acrescenta nada (3,25 contra 3,28).
# - **Ações possíveis:** expor carvão perto do açougue de sexta a domingo (risco: ocupar espaço nobre com item barato); combo de café e açúcar (risco: dar desconto a quem já compraria os dois).
# - **Item 6:** com 100 cestas embaralhadas, surgem em média 11 regras com lift de 1,5 ou mais, por pura sorte. Com 1.000, quase nenhuma (0,4). Regra com poucas cestas precisa ser conferida em outro mês.
#
# </details>

# %% [markdown]
# ## Para o projeto (CP4)
# 1. Regra boa muda uma decisão. Se a regra for verdade, o que se faz diferente na segunda-feira?
# 2. Associação não é causa. Proponham um teste em parte das lojas antes de mudar todas.
