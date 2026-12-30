# %% [markdown]
# # N08 – Desmontar uma série e ler a ACF e a PACF
# **Análise Preditiva de Negócios · Aula 8 · em duplas**
#
# **Pergunta de negócio:** quanto das vendas de cada mês é crescimento, quanto é calendário e quanto é surpresa?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivo: `vendas_mensais.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. Abrir e olhar
# Toda análise de série começa por este gráfico e pela pergunta: falta algum mês?

# %%
import os
import pandas as pd
import matplotlib.pyplot as plt
import warnings; warnings.filterwarnings("ignore")

arquivo = "vendas_mensais.csv"
if not os.path.exists(arquivo):          # no Colab, pede o arquivo da base
    from google.colab import files
    files.upload()

serie = pd.read_csv(arquivo, index_col="mes", parse_dates=True)
vendas = serie["vendas_mil"].asfreq("MS")            # MS: início de cada mês
print(len(vendas), "meses, lacunas:", vendas.isna().sum())
vendas.plot(figsize=(9, 3), title="Vendas da Rede Aroeira (R$ mil)"); plt.show()

# %% [markdown]
# ### 2. Decompor
# `multiplicative`: tendência × estação × resto. O índice 1,29 em dezembro quer dizer 29% acima da média.

# %%
from statsmodels.tsa.seasonal import seasonal_decompose
partes = seasonal_decompose(vendas, model="multiplicative", period=12)
partes.plot(); plt.show()

meses = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
indice = pd.Series(partes.seasonal.iloc[:12].values, index=meses)
print(indice.round(3).to_string())

# %% [markdown]
# **Entregue:** uma frase para o gerente sobre **setembro**, usando o índice sazonal:
#
# > 
#
# ## Nível 2 – Modificar
# ### 3. Um mês foi melhor que o outro?
# Compare dois meses de 2026 **sem** o efeito do calendário.

# %%
a, b = "nov", "out"                                  # Altere aqui

ano = pd.Series(vendas["2026"].values, index=meses)
for m in (a, b):
    print(f"{m}: vendeu {ano[m]:.0f}; sem a estação, {ano[m] / indice[m]:.0f}")
print(f"Diferença nas vendas: {100 * (ano[a] / ano[b] - 1):.1f}%")
print(f"Diferença sem a estação: {100 * ((ano[a] / indice[a]) / (ano[b] / indice[b]) - 1):.1f}%")

# %% [markdown]
# ### 4. ACF e PACF
# Troque `serie_analisada` pelas opções do comentário e veja as barras mudarem.

# %%
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
serie_analisada = vendas                             # Altere aqui: vendas.diff().dropna()   ou   vendas.pct_change(12).dropna()

fig, eixos = plt.subplots(1, 2, figsize=(11, 3))
plot_acf(serie_analisada, lags=24, ax=eixos[0], title="ACF: ligação total")
plot_pacf(serie_analisada, lags=24, ax=eixos[1], title="PACF: ligação direta", method="ywm")
plt.show()

# %% [markdown]
# **Responda:** o que há no atraso 12 da ACF das vendas? E depois de `pct_change(12)`?
#
# ### 5. Teste ADF
# O teste parte da ideia de que a série **não** é estacionária. Valor p abaixo de 0,05 é evidência contra essa ideia.

# %%
from statsmodels.tsa.stattools import adfuller
for nome, s in {"vendas": vendas, "variação em 12 meses": vendas.pct_change(12).dropna()}.items():
    print(f"{nome}: valor p = {adfuller(s)[1]:.3f}")

# %% [markdown]
# ## Nível 3 – Desafio
# ### 6. O que há no resto?
# O resto guarda o que não é tendência nem estação. Junte-o com a coluna `campanha` e descubra.

# %%
resto = pd.DataFrame({"resto": partes.resid, "campanha": serie["campanha"]}).dropna()
print(resto.groupby("campanha")["resto"].mean().round(3).to_string())
resto.sort_values("resto", ascending=False).head(6).round(3)

# %% [markdown]
# ### 7. Séries que sobem juntas
# Duas séries sorteadas em separado. Mude a semente algumas vezes e compare as duas correlações.

# %%
import numpy as np
semente = 3                                          # Altere aqui
r = np.random.default_rng(semente)
a, b = (pd.Series(60 + np.cumsum(r.normal(1.7, 3.2, 48))) for _ in range(2))
print("Correlação entre os valores:   ", round(a.corr(b), 2))
print("Correlação entre as variações: ", round(a.diff().corr(b.diff()), 2))

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Setembro:** “setembro costuma vender 9% menos que um mês médio; se vendeu R$ 704 mil em 2026, isso equivale a um mês de R$ 777 mil sem o efeito do calendário”.
# - **Item 3:** novembro vendeu 8,2% mais que outubro. Sem a estação, 0,4% a menos: um empate.
# - **Item 4:** nas vendas, a barra do atraso 12 (0,59) se destaca: é a estação. Com `pct_change(12)`, a tendência e a estação saem. O atraso 12 fica negativo (−0,49), efeito comum de comparar com o ano anterior.
# - **Item 5:** vendas, 0,977; variação em 12 meses, 0,024. Só a segunda pode ser tratada como estacionária.
# - **Desafio:** com campanha, o resto médio é 1,045; sem, 0,982. Os seis maiores restos são de meses com campanha. O encontro 5 usa essa informação para prever.
# - **Item 7:** a correlação alta entre os valores vem só do fato de as duas crescerem.
#
# </details>

# %% [markdown]
# ## Para o projeto
# 1. O grupo tem uma série? Rode o item 1 com ela e conte as lacunas.
# 2. Vai comparar duas medidas ao longo do tempo? Compare as **variações**, e não os valores.
