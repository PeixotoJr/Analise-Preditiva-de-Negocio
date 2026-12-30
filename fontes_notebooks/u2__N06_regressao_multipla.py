# %% [markdown]
# # N06 – Regressão múltipla: escolher entre modelos
# **Análise Preditiva de Negócios · Aula 6 · em duplas**
#
# **Pergunta de negócio:** qual faturamento esperar de cada loja, e que lojas estão abaixo do que poderiam?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivo: `lojas_bruta.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. A mesma preparação do N05, em uma célula

# %%
import os
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

arquivo = "lojas_bruta.csv"
if not os.path.exists(arquivo):          # no Colab, pede o arquivo da base
    from google.colab import files
    files.upload()

base = pd.read_csv(arquivo).drop_duplicates()
base["tipo_ponto"] = base["tipo_ponto"].str.strip().str.lower()
base.loc[base["faturamento_mil"] > 1000, "faturamento_mil"] /= 10
base["shopping"] = (base["tipo_ponto"] == "shopping").astype(int)
treino, teste = train_test_split(base, test_size=0.3, random_state=42)
mediana = treino["fluxo_dia"].median()
treino, teste = treino.fillna({"fluxo_dia": mediana}), teste.fillna({"fluxo_dia": mediana})
print(len(treino), len(teste), mediana)

# %% [markdown]
# ### 2. O modelo B, com quatro variáveis

# %%
B = ["divulgacao_mil", "fluxo_dia", "area_m2", "shopping"]
modelo_b = LinearRegression().fit(treino[B], treino["faturamento_mil"])
print("Intercepto:", modelo_b.intercept_.round(1))
for nome, valor in zip(B, modelo_b.coef_):
    print(f"{nome:15s} {valor:7.3f}")

# %% [markdown]
# **Leitura:** cada coeficiente vale **mantendo as outras variáveis iguais**. No N05, a divulgação sozinha tinha inclinação de 13,36. Aqui tem 5,14. O resto era o ponto da loja.
#
# ## Nível 2 – Modificar
# ### 3. Crie o modelo D
# Escolha **três** variáveis. Opções: `divulgacao_mil`, `fluxo_dia`, `area_m2`, `shopping`, `vagas`, `idade_gerente`, `dist_praia_km`.

# %%
D = ["fluxo_dia", "area_m2", "shopping"]              # Altere aqui

def avaliar(x):
    m = LinearRegression().fit(treino[x], treino["faturamento_mil"])
    r2, n, k = m.score(treino[x], treino["faturamento_mil"]), len(treino), len(x)
    e = teste["faturamento_mil"] - m.predict(teste[x])
    return {"variáveis": k, "R2 ajustado": 1 - (1 - r2) * (n - 1) / (n - k - 1),
            "MAE": e.abs().mean(), "RMSE": (e ** 2).mean() ** 0.5}

modelos = {"A": ["divulgacao_mil"], "B": B, "C": B + ["idade_gerente", "dist_praia_km", "vagas"], "D": D}
pd.DataFrame({nome: avaliar(x) for nome, x in modelos.items()}).T.round(3)

# %% [markdown]
# **Complete:** “Escolhemos o modelo ____ porque ele erra, em média, R$ ____ mil e ____.”
#
# ### 4. Prever uma loja nova
# Mude os valores e veja o faturamento esperado. Fique dentro do que os dados mostram: área de 60 a 400 m², por exemplo.

# %%
nova = {"divulgacao_mil": 6, "fluxo_dia": 450, "area_m2": 200, "shopping": 0}   # Altere aqui
prev = modelo_b.predict(pd.DataFrame([nova])[B])[0]
mae = avaliar(B)["MAE"]
print(f"Faturamento esperado: R$ {prev:.0f} mil. Em lojas novas, o erro médio foi de R$ {mae:.0f} mil, para mais ou para menos.")

# %% [markdown]
# ## Nível 3 – Desafio
# ### 5. Que lojas visitar primeiro?
# Resíduo = real − previsto. Resíduo muito negativo: a loja vende menos do que o perfil dela sugere. Isso é um **convite para investigar**, e não uma sentença sobre o gerente.

# %%
visita = teste.assign(previsto=modelo_b.predict(teste[B]))
visita["residuo"] = visita["faturamento_mil"] - visita["previsto"]
visita.sort_values("residuo")[["loja", "faturamento_mil", "previsto", "residuo", "tipo_ponto"]].head(5).round(1)

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 3:** o D que vem pronto, sem divulgação, erra R$ 18,9 mil. Com divulgação, área e shopping, o erro é de R$ 17,9 mil. O B erra R$ 17,1 mil, e o C, R$ 16,8 mil, com sete variáveis. B e C empatam: fique com o mais simples. Trocar o B por três variáveis é uma decisão de custo.
# - **Cuidado:** testar dezenas de combinações e ficar com a de menor erro no teste é decorar o teste. A validação cruzada, na aula 14, resolve.
# - **Item 4:** a loja do exemplo deve faturar perto de R$ 161 mil.
# - **Item 5:** a L092 vendeu R$ 40,7 mil abaixo do esperado. Pode ser gestão, mas também uma obra na rua ou um dado errado. Pergunte antes de concluir.
#
# </details>

# %% [markdown]
# ## Para o projeto
# 1. Qual seria o “prever sempre a média” do problema do grupo?
# 2. Que variável vocês gostariam de ter e não têm? Existe uma substituta?
