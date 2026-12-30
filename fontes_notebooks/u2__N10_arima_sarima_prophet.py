# %% [markdown]
# # N10 – ARIMA, SARIMA, Prophet e *backtesting*
# **Análise Preditiva de Negócios · Aula 10 · em duplas**
#
# **Pergunta de negócio:** o modelo sofisticado compensa?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivo: `vendas_mensais.csv`. A última célula de código leva cerca de um minuto.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. Abrir e definir o teste

# %%
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import logging, warnings
warnings.filterwarnings("ignore"); logging.getLogger("cmdstanpy").setLevel(logging.ERROR)
try:
    from prophet import Prophet
except ImportError:                      # se faltar, tire o # da linha abaixo, execute e rode de novo
    # !pip install prophet
    raise

arquivo = "vendas_mensais.csv"
if not os.path.exists(arquivo):          # no Colab, pede o arquivo da base
    from google.colab import files
    files.upload()

serie = pd.read_csv(arquivo, index_col="mes", parse_dates=True).asfreq("MS")
vendas, campanha = serie["vendas_mil"], serie["campanha"]
meses_teste = 12                                     # Altere aqui, no item 5: 6
treino, teste = vendas[:-meses_teste], vendas[-meses_teste:]
log = np.log(treino)                                 # o log estabiliza a sazonalidade
print(len(treino), "meses de treino e", len(teste), "de teste")

# %% [markdown]
# ### 2. Identificar: o que as barras sugerem?
# A série é comparada com o mês anterior (d = 1) e com o ano anterior (D = 1).

# %%
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
z = log.diff().diff(12).dropna()
fig, eixos = plt.subplots(1, 2, figsize=(11, 3))
plot_acf(z, lags=16, ax=eixos[0], title="ACF: sugere q e Q")
plot_pacf(z, lags=16, ax=eixos[1], title="PACF: sugere p e P", method="ywm")
plt.show()

# %% [markdown]
# ### 3. Estimar e conferir

# %%
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.stats.diagnostic import acorr_ljungbox
def ajustar(y, ordem=(0, 1, 1), sazonal=(0, 1, 1, 12), exog=None):
    return SARIMAX(y, exog=exog, order=ordem, seasonal_order=sazonal).fit(disp=False, maxiter=200)

candidatos = [(0, 1, 1), (1, 1, 0), (1, 1, 1)]       # Altere aqui: inclua outros (p, 1, q)
for ordem in candidatos:
    m = ajustar(log, ordem)
    p = acorr_ljungbox(m.resid.iloc[13:], lags=[12])["lb_pvalue"].iloc[0]
    print(ordem, "AIC =", round(m.aic, 1), "| valor p do resíduo =", round(p, 2))

# %% [markdown]
# **Leitura:** AIC menor é melhor, e diferença de até 2 pontos é empate. No resíduo, valor p **abaixo** de 0,05 é má notícia: sobrou padrão.
#
# ### 4. O placar

# %%
from statsmodels.tsa.holtwinters import ExponentialSmoothing
h = meses_teste
op_hw = {"trend": "add", "seasonal": "mul", "seasonal_periods": 12, "initialization_method": "estimated"}
dados = serie.reset_index().rename(columns={"mes": "ds", "vendas_mil": "y"})     # nomes que o Prophet exige
def ajustar_prophet(d):
    m = Prophet(seasonality_mode="multiplicative", yearly_seasonality=True, weekly_seasonality=False, daily_seasonality=False)
    m.add_regressor("campanha")
    return m.fit(d)

sarima, prophet = ajustar(log, exog=campanha[:-h]), ajustar_prophet(dados[:-h])
previsoes = {
    "Ingênua sazonal": vendas.shift(12)[-h:],
    "Holt-Winters": ExponentialSmoothing(treino, **op_hw).fit().forecast(h),
    "SARIMA": np.exp(ajustar(log).forecast(h)),
    "SARIMA + campanha": np.exp(sarima.forecast(h, exog=campanha[-h:])),
    "Prophet + campanha": prophet.predict(dados[-h:]).set_index("ds")["yhat"]}

placar = pd.DataFrame({n: {"MAE": (teste - p).abs().mean(), "MAPE (%)": 100 * ((teste - p) / teste).abs().mean()} for n, p in previsoes.items()}).T
placar.sort_values("MAE").round(1)

# %% [markdown]
# **Entregue:** esta tabela e uma frase com a sua **recomendação**.
#
# ## Nível 2 – Modificar
# ### 5. E se o teste fosse outro?
# Volte ao item 1, troque `meses_teste` para **6** e execute tudo de novo, até o placar. A ordem muda? O que isso diz sobre confiar em um único teste?
#
# Depois, **volte para 12**.
#
# ### 6. E se a campanha de agosto não acontecer?

# %%
mes = "2026-08-01"                                   # Altere aqui: outro mês com campanha em 2026 é fevereiro ou abril
sem = campanha.copy(); sem[mes] = 0
dados_sem = dados.copy(); dados_sem.loc[dados_sem["ds"] == mes, "campanha"] = 0

novo_s = np.exp(sarima.forecast(h, exog=sem[-h:]))[mes]
novo_p = prophet.predict(dados_sem[-h:]).set_index("ds")["yhat"][mes]
print(f"SARIMA:  de {previsoes['SARIMA + campanha'][mes]:.0f} para {novo_s:.0f} (R$ mil)")
print(f"Prophet: de {previsoes['Prophet + campanha'][mes]:.0f} para {novo_p:.0f} (R$ mil)")

# %% [markdown]
# ## Nível 3 – Desafio
# ### 7. Preveja uma faixa

# %%
confianca = 0.80                                     # Altere aqui: 0.50 ou 0.95
f = sarima.get_forecast(h, exog=campanha[-h:])
faixa = np.exp(f.conf_int(alpha=1 - confianca))
dentro = ((teste >= faixa.iloc[:, 0]) & (teste <= faixa.iloc[:, 1])).sum()

plt.figure(figsize=(9, 3.5)); plt.fill_between(teste.index, faixa.iloc[:, 0], faixa.iloc[:, 1], alpha=0.25)
plt.plot(np.exp(f.predicted_mean), label="Previsto"); plt.plot(teste, "o-", color="black", label="Real")
plt.legend(); plt.ylabel("Vendas (R$ mil)"); plt.title(f"Faixa de {confianca:.0%}: {dentro} de {h} meses dentro"); plt.show()

# %% [markdown]
# ### 8. *Backtesting*: 24 testes, em vez de um

# %%
def testar(prever, inicio=48):
    e = [abs(vendas.iloc[i] - prever(i)) for i in range(inicio, len(vendas))]
    return round(float(np.mean(e)), 1)
def f_sarima(i): return np.exp(ajustar(np.log(vendas[:i]), exog=campanha[:i]).forecast(1, exog=campanha[i:i + 1])).iloc[0]
def f_prophet(i): return ajustar_prophet(dados[:i]).predict(dados[i:i + 1])["yhat"].iloc[0]
def f_hw(i): return ExponentialSmoothing(vendas[:i], **op_hw).fit().forecast(1).iloc[0]

for nome, f in {"Ingênua sazonal": lambda i: vendas.iloc[i - 12], "Holt-Winters": f_hw, "Prophet + campanha": f_prophet, "SARIMA + campanha": f_sarima}.items():
    print(f"{nome:18s} MAE = {testar(f)}")

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 3:** o (0, 1, 1) tem o menor AIC. O (1, 1, 0) ainda deixa padrão no resíduo.
# - **Item 4:** SARIMA com campanha, 19,4; SARIMA, 26,9; Holt-Winters, 29,4; Prophet, 39,4; ingênua sazonal, 79,7.
# - **Item 5:** a ordem muda. Com 6 meses, vence o Holt-Winters (18,4), seguido do SARIMA (22,0), do SARIMA com campanha (27,0) e do Prophet (30,2). Seis meses são poucos para decidir: por isso o *backtesting*.
# - **Item 6:** o SARIMA cai cerca de R$ 65 mil, e o Prophet, R$ 54 mil. É o efeito que cada um atribui à campanha.
# - **Item 7:** com faixa de 80%, 11 dos 12 meses ficam dentro.
# - **Item 8:** SARIMA com campanha, 16,7; Prophet, 27,9; Holt-Winters, 31,4; ingênua sazonal, 61,1.
# - **Uma recomendação possível:** “SARIMA, se o marketing definir as campanhas antes; sem isso, Holt-Winters”.
#
# Os números do Prophet podem variar um pouco conforme a versão instalada.
#
# </details>

# %% [markdown]
# ## Para o projeto
# 1. Que evento conhecido **antes** poderia entrar no modelo do grupo: feriado, promoção, volta às aulas?
# 2. Quem vai atualizar a previsão todo mês? Se ninguém souber usar o SARIMA, o Holt-Winters pode ser a melhor escolha.
