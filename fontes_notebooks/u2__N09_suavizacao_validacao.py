# %% [markdown]
# # N09 – Suavização e validação no tempo
# **Análise Preditiva de Negócios · Aula 9 · em duplas**
#
# **Pergunta de negócio:** em dezembro de 2025, quanto prever para cada mês de 2026?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivo: `vendas_mensais.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. Guardar o futuro e começar pelas ingênuas
# Nada de sorteio: o teste é o período mais recente.

# %%
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import warnings; warnings.filterwarnings("ignore")

arquivo = "vendas_mensais.csv"
if not os.path.exists(arquivo):          # no Colab, pede o arquivo da base
    from google.colab import files
    files.upload()

vendas = pd.read_csv(arquivo, index_col="mes", parse_dates=True).asfreq("MS")["vendas_mil"]
meses_teste = 12
treino, teste = vendas[:-meses_teste], vendas[-meses_teste:]

previsoes = {
    "Ingênua": pd.Series(treino.iloc[-1], index=teste.index),
    "Ingênua sazonal": pd.Series(vendas.shift(12)[-meses_teste:], index=teste.index)}

# %% [markdown]
# ### 2. Suavizações

# %%
from statsmodels.tsa.holtwinters import ExponentialSmoothing, SimpleExpSmoothing
op = {"initialization_method": "estimated"}
previsoes["Suavização simples"] = SimpleExpSmoothing(treino, **op).fit().forecast(meses_teste)
previsoes["Holt"] = ExponentialSmoothing(treino, trend="add", **op).fit().forecast(meses_teste)
op_hw = {"trend": "add", "seasonal": "mul", "seasonal_periods": 12, **op}
previsoes["Holt-Winters"] = ExponentialSmoothing(treino, **op_hw).fit().forecast(meses_teste)

# %% [markdown]
# ## Nível 2 – Modificar
# ### 3. A sua média móvel e o seu alfa

# %%
janela = 3                                           # Altere aqui: de 1 a 24
alfa = 0.3                                           # Altere aqui: de 0.05 a 1

previsoes["Média móvel (sua)"] = pd.Series(treino.iloc[-janela:].mean(), index=teste.index)
nivel = treino.iloc[0]
for v in treino:                                     # nova previsão = alfa x observado + (1 - alfa) x anterior
    nivel = alfa * v + (1 - alfa) * nivel
previsoes["Seu alfa"] = pd.Series(nivel, index=teste.index)

def erros(real, prev):
    e = real - prev
    return {"MAE": e.abs().mean(), "RMSE": (e ** 2).mean() ** 0.5, "MAPE (%)": 100 * (e / real).abs().mean()}

placar = pd.DataFrame({n: erros(teste, p) for n, p in previsoes.items()}).T.sort_values("MAE")
placar.round(1)

# %% [markdown]
# ### 4. Ver é melhor que ler

# %%
mostrar = ["Ingênua sazonal", "Holt-Winters"]         # Altere aqui: nomes que estão no placar
teste.plot(figsize=(9, 3.5), label="Real", linewidth=3, color="black")
for n in mostrar: previsoes[n].plot(label=n, marker="o")
plt.legend(); plt.ylabel("Vendas (R$ mil)"); plt.title("2026: real e previsto"); plt.show()

# %% [markdown]
# ### 5. O engano de embaralhar
# O mesmo modelo, testado de dois jeitos. Ele prevê cada mês pela média dos dois meses de treino mais próximos.

# %%
from sklearn.model_selection import KFold, TimeSeriesSplit, cross_val_score
from sklearn.neighbors import KNeighborsRegressor
X = np.arange(len(vendas)).reshape(-1, 1)            # a única variável é o tempo
for nome, cv in {"Embaralhada": KFold(5, shuffle=True, random_state=42), "Temporal": TimeSeriesSplit(5)}.items():
    mae = -cross_val_score(KNeighborsRegressor(2), X, vendas, cv=cv, scoring="neg_mean_absolute_error")
    print(f"{nome:12s} MAE = {mae.mean():.1f}")

# %% [markdown]
# ## Nível 3 – Desafio
# ### 6. Testar várias vezes
# Um só teste pode dar sorte. Aqui, cada mês é previsto com tudo o que já se sabia.

# %%
inicio = 48                                          # Altere aqui: janela inicial, de 36 a 60
def testar(prever):
    e = [abs(vendas.iloc[i] - prever(i)) for i in range(inicio, len(vendas))]
    return len(e), round(float(np.mean(e)), 1)

print("Ingênua sazonal (previsões, MAE):", testar(lambda i: vendas.iloc[i - 12]))
print("Média móvel     (previsões, MAE):", testar(lambda i: vendas.iloc[i - janela:i].mean()))
print("Holt-Winters    (previsões, MAE):", testar(lambda i: ExponentialSmoothing(vendas[:i], **op_hw).fit().forecast(1).iloc[0]))

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 3:** com janela de 5 meses, o MAE cai para 56,6; com 12, sobe para 78,9. Nenhuma média móvel chega perto do Holt-Winters (29,4), porque ela não conhece a estação.
# - **Atenção:** escolher a janela olhando o teste é um atalho perigoso. Em um projeto, escolha com o treino.
# - **Item 5:** o modelo parece errar R$ 49 mil, mas erra R$ 95 mil. Embaralhar mostra o futuro ao treino.
# - **Item 6:** 24 previsões. Holt-Winters, 31,4; ingênua sazonal, 61,1. A vantagem se mantém em vários testes, e isso convence mais que um resultado só.
#
# </details>

# %% [markdown]
# ## Para o projeto
# 1. Grupo com série: calcule a ingênua e a ingênua sazonal **hoje**. Elas são o modelo de referência do CP3.
# 2. Traduza o MAE em dinheiro. Quanto custa cada R$ 1 mil de erro, em sobra ou em falta?
