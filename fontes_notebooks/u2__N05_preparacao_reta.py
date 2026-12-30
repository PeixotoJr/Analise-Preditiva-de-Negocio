# %% [markdown]
# # N05 – Preparar a base e ajustar uma reta
# **Análise Preditiva de Negócios · Aula 5 · em duplas**
#
# **Pergunta de negócio:** quanto a verba de divulgação se associa ao faturamento das lojas?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivo: `lojas_bruta.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. Vistoria da base bruta

# %%
import os
import pandas as pd
import matplotlib.pyplot as plt

arquivo = "lojas_bruta.csv"
if not os.path.exists(arquivo):          # no Colab, pede o arquivo da base
    from google.colab import files
    files.upload()

base = pd.read_csv(arquivo)
print("Linhas e colunas:", base.shape)
print("Linhas repetidas:", base.duplicated().sum())
print("Fluxo ausente:", base["fluxo_dia"].isna().sum())
print(base["tipo_ponto"].value_counts().to_string())
print("Maiores faturamentos:", base["faturamento_mil"].nlargest(3).tolist())

# %% [markdown]
# **Anote os cinco problemas** antes de continuar: linhas repetidas, valores ausentes, texto escrito de formas diferentes, um valor extremo e uma coluna de texto que o modelo não entende.
#
# ### 2. Limpar, com motivo
# O faturamento de R$ 1.812 mil foi conferido na nota fiscal: era R$ 181,2 mil.

# %%
base = base.drop_duplicates()                        # contariam duas vezes
base["tipo_ponto"] = base["tipo_ponto"].str.strip().str.lower()
erro = base["faturamento_mil"] > 1000                # um zero a mais na digitação
base.loc[erro, "faturamento_mil"] /= 10
base["shopping"] = (base["tipo_ponto"] == "shopping").astype(int)
print(base.shape, base["tipo_ponto"].unique().tolist(), "| corrigidos:", erro.sum())

# %% [markdown]
# ### 3. Separar antes de calcular
# A mediana usa **só o treino**. Se usar as 120 lojas, o teste já contou algo ao modelo.

# %%
from sklearn.model_selection import train_test_split
treino, teste = train_test_split(base, test_size=0.3, random_state=42)

mediana = treino["fluxo_dia"].median()
treino = treino.fillna({"fluxo_dia": mediana})
teste = teste.fillna({"fluxo_dia": mediana})
print(len(treino), "lojas no treino,", len(teste), "no teste, mediana do fluxo:", mediana)

# %% [markdown]
# ## Nível 2 – Modificar
# ### 4. A reta
# Execute com `divulgacao_mil`. Depois teste `fluxo_dia` e `area_m2`. Qual das três, sozinha, erra menos no teste?

# %%
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
variavel = "divulgacao_mil"                          # Altere aqui

reta = LinearRegression().fit(treino[[variavel]], treino["faturamento_mil"])
previsto = reta.predict(teste[[variavel]])
print(f"faturamento = {reta.intercept_:.1f} + {reta.coef_[0]:.3f} x {variavel}")
print("R2 no treino:", round(reta.score(treino[[variavel]], treino["faturamento_mil"]), 3))
print("MAE no teste (R$ mil):", round(mean_absolute_error(teste["faturamento_mil"], previsto), 1))
print("MAE de prever sempre a média:", round((teste["faturamento_mil"] - treino["faturamento_mil"].mean()).abs().mean(), 1))

ordem = treino[[variavel]].sort_values(variavel)
plt.scatter(treino[variavel], treino["faturamento_mil"], alpha=0.6)
plt.plot(ordem[variavel], reta.predict(ordem), color="darkorange", linewidth=3)
plt.xlabel(variavel); plt.ylabel("Faturamento (R$ mil)"); plt.title("Lojas do treino e a reta"); plt.show()

# %% [markdown]
# **Escreva a leitura da inclinação** com `divulgacao_mil`, em uma frase para o gerente. Não use “causa”:
#
# > 
#
# ### 5. Confira a conta feita à mão
# São os cinco meses do exercício e do laboratório H01.

# %%
x = pd.DataFrame({"divulgacao": [1, 2, 3, 4, 5]})
y = [12, 15, 19, 22, 27]
mao = LinearRegression().fit(x, y)
nova = 6                                             # Altere aqui: divulgação em R$ mil
print(f"vendas = {mao.intercept_:.1f} + {mao.coef_[0]:.1f} x divulgação")
print("Previsão para", nova, ":", mao.predict(pd.DataFrame({"divulgacao": [nova]})).round(1)[0])

# %% [markdown]
# ## Nível 3 – Desafio
# O que teria acontecido **sem** a limpeza? A célula ajusta a mesma reta na base bruta. Compare a inclinação e explique a diferença.

# %%
bruta = pd.read_csv(arquivo)
suja = LinearRegression().fit(bruta[["divulgacao_mil"]], bruta["faturamento_mil"])
limpa = LinearRegression().fit(base[["divulgacao_mil"]], base["faturamento_mil"])
for nome, m, d in [("Base bruta", suja, bruta), ("Base limpa", limpa, base)]:
    print(f"{nome}: inclinação {m.coef_[0]:.2f}, R2 {m.score(d[['divulgacao_mil']], d['faturamento_mil']):.3f}")

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 4:** é um empate. Sozinhas, divulgação e área erram R$ 29,8 mil; o fluxo, R$ 29,5 mil. As três vencem a média, que erra R$ 45,3 mil.
# - **Inclinação:** “entre duas lojas com R$ 1 mil de diferença na divulgação, o faturamento difere, em média, em R$ 13,4 mil”. Dizer que a verba **causa** isso vai além dos dados.
# - **Item 5:** vendas = 7,9 + 3,7 × divulgação; para 6, a previsão é 30,1. O valor 6 já está fora do intervalo observado, de 1 a 5: use com cautela.
# - **Desafio:** na base bruta, o R² cai de 0,529 para 0,109. Um único zero a mais, em 123 linhas, quase esconde a relação.
#
# </details>

# %% [markdown]
# ## Para o projeto (CP2)
# 1. Abra a base do grupo e repita a vistoria do item 1. Quantos problemas de cada tipo?
# 2. Para cada um, escreva a **decisão** e o **motivo**. Esse registro entra no relatório.
