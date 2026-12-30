# Códigos dos slides da Unidade II (encontros 3 a 8). Cada célula "# %%" vira dois arquivos em slides/dados:
# o código (.py) e a saída real (.txt). Execute com scripts/executa_codigos.py.

# %% e3_a
import pandas as pd
base = pd.read_csv("lojas_bruta.csv")
print("Linhas e colunas:", base.shape)
print("Linhas repetidas:", base.duplicated().sum())
print("Fluxo ausente:", base["fluxo_dia"].isna().sum())
print(base["tipo_ponto"].value_counts().to_string())
print("Maiores vendas:", base["faturamento_mil"].nlargest(3).tolist())

# %% e3_b
base = base.drop_duplicates()                        # tira linhas repetidas
base["tipo_ponto"] = base["tipo_ponto"].str.strip().str.lower()
erro = base["faturamento_mil"] > 1000                # um zero a mais na digitação
base.loc[erro, "faturamento_mil"] /= 10
print(base.shape, base["tipo_ponto"].unique().tolist(), "| corrigidos:", erro.sum())

# %% e3_c
from sklearn.model_selection import train_test_split
base["shopping"] = (base["tipo_ponto"] == "shopping").astype(int)
treino, teste = train_test_split(base, test_size=0.3, random_state=42)

mediana = treino["fluxo_dia"].median()               # calculada só no treino
treino = treino.fillna({"fluxo_dia": mediana})
teste = teste.fillna({"fluxo_dia": mediana})
print(len(treino), len(teste), mediana)

# %% e3_d
from sklearn.linear_model import LinearRegression
reta = LinearRegression().fit(treino[["divulgacao_mil"]], treino["faturamento_mil"])
print("Intercepto:", reta.intercept_.round(1))
print("Inclinação:", reta.coef_[0].round(2))
print("R2 no treino:", round(reta.score(treino[["divulgacao_mil"]], treino["faturamento_mil"]), 3))

# %% e3_e
colunas = ["divulgacao_mil", "fluxo_dia", "area_m2", "shopping"]
multipla = LinearRegression().fit(treino[colunas], treino["faturamento_mil"])
print("Intercepto:", multipla.intercept_.round(1))
for nome, valor in zip(colunas, multipla.coef_):
    print(f"{nome:15s} {valor:7.3f}")

# %% e3_f
from sklearn.metrics import mean_absolute_error, root_mean_squared_error
extras = ["idade_gerente", "dist_praia_km", "vagas"]
modelos = {"A": ["divulgacao_mil"], "B": colunas, "C": colunas + extras}
for nome, x in modelos.items():
    m = LinearRegression().fit(treino[x], treino["faturamento_mil"])
    r2, n, k = m.score(treino[x], treino["faturamento_mil"]), len(treino), len(x)
    aj = 1 - (1 - r2) * (n - 1) / (n - k - 1)
    prev = m.predict(teste[x]); real = teste["faturamento_mil"]
    print(nome, f"R2={r2:.3f} ajustado={aj:.3f}",
          f"MAE={mean_absolute_error(real, prev):.1f} RMSE={root_mean_squared_error(real, prev):.1f}")

# %% e4_a
import pandas as pd
from sklearn.linear_model import LinearRegression, Ridge
base = pd.read_csv("lojas.csv")
base["shopping"] = (base["tipo_ponto"] == "shopping").astype(int)
x = ["area_m2", "vagas", "fluxo_dia", "divulgacao_mil", "shopping"]
for alvo in x:
    outras = [c for c in x if c != alvo]
    r2 = LinearRegression().fit(base[outras], base[alvo]).score(base[outras], base[alvo])
    print(f"{alvo:15s} VIF = {1 / (1 - r2):5.1f}")

# %% e4_b
serie = pd.read_csv("vendas_mensais.csv", index_col="mes", parse_dates=True)
vendas = serie["vendas_mil"].asfreq("MS")            # MS: início de cada mês
print(len(vendas), "meses, lacunas:", vendas.isna().sum())
print(vendas.head(3).to_string())

# %% e4_c
from statsmodels.tsa.seasonal import seasonal_decompose
partes = seasonal_decompose(vendas, model="multiplicative", period=12)
indices = partes.seasonal.iloc[:12].round(2)
print("Dezembro:", indices.iloc[11], "| Julho:", indices.iloc[6], "| Fevereiro:", indices.iloc[1])

# %% e4_d
from statsmodels.tsa.stattools import acf, adfuller
print("Autocorrelação, defasagens 1 e 12:", acf(vendas, nlags=12)[[1, 12]].round(2))
print("ADF, valor p na série original:", round(adfuller(vendas)[1], 3))
crescimento = (vendas / vendas.shift(12) - 1).dropna()  # variação sobre o mesmo mês do ano anterior
print("Crescimento médio em 12 meses:", round(100 * crescimento.mean(), 1), "%")

# %% e4_e
from statsmodels.tsa.stattools import pacf
print("ACF  1 a 3:", acf(vendas, nlags=3)[1:].round(2))
print("PACF 1 a 3:", pacf(vendas, nlags=3, method="ywm")[1:].round(2))

# Para ver os gráficos:
# from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
# plot_acf(vendas, lags=24); plot_pacf(vendas, lags=24)

# %% e5_a
import pandas as pd
serie = pd.read_csv("vendas_mensais.csv", index_col="mes", parse_dates=True).asfreq("MS")
vendas = serie["vendas_mil"]
treino, teste = vendas[:-12], vendas[-12:]           # os 12 meses mais recentes ficam fora

ingenua = pd.Series(treino.iloc[-1], index=teste.index)          # repete o último mês
sazonal = pd.Series(treino.iloc[-12:].values, index=teste.index) # repete o ano anterior
media3 = pd.Series(treino.iloc[-3:].mean(), index=teste.index)   # média dos 3 últimos

# %% e5_b
from statsmodels.tsa.holtwinters import ExponentialSmoothing, SimpleExpSmoothing
op = {"initialization_method": "estimated"}
simples = SimpleExpSmoothing(treino, **op).fit().forecast(12)
holt = ExponentialSmoothing(treino, trend="add", **op).fit().forecast(12)
op_hw = {"trend": "add", "seasonal": "mul", "seasonal_periods": 12, **op}
modelo_hw = ExponentialSmoothing(treino, **op_hw).fit()
hw = modelo_hw.forecast(12)

# %% e5_c
def erros(real, prev):
    e = real - prev
    return e.abs().mean(), (e**2).mean() ** 0.5, 100 * (e / real).abs().mean()

previsoes = {"Ingenua": ingenua, "Media movel (3)": media3, "Suav. simples": simples, "Holt": holt,
             "Ingenua sazonal": sazonal, "Holt-Winters": hw}
for nome, prev in previsoes.items():
    mae, rmse, mape = erros(teste, prev)
    print(f"{nome:16s} MAE={mae:6.1f}  RMSE={rmse:6.1f}  MAPE={mape:5.1f}%")

# %% e5_d
import numpy as np
from sklearn.model_selection import KFold, TimeSeriesSplit, cross_val_score
from sklearn.neighbors import KNeighborsRegressor
X = np.arange(len(vendas)).reshape(-1, 1)            # a única variável é o tempo
modelo = KNeighborsRegressor(n_neighbors=2)
esquemas = {"Embaralhada": KFold(5, shuffle=True, random_state=42), "Temporal": TimeSeriesSplit(5)}
for nome, cv in esquemas.items():
    mae = -cross_val_score(modelo, X, vendas, cv=cv, scoring="neg_mean_absolute_error")
    print(f"{nome:12s} MAE = {mae.mean():.1f}")

# %% e5_id
from statsmodels.tsa.stattools import acf, pacf
log = np.log(treino)                                 # o log estabiliza a sazonalidade
z = log.diff().diff(12).dropna()                     # tira a tendência e a sazonalidade
print("Sobraram", len(z), "meses. Faixa do acaso: +/-", round(2 / len(z) ** 0.5, 2))
print("ACF  nas defasagens 1, 2 e 12:", acf(z, nlags=12)[[1, 2, 12]].round(2))
print("PACF nas defasagens 1, 2 e 12:", pacf(z, nlags=12, method="ywm")[[1, 2, 12]].round(2))

# %% e5_e
from statsmodels.tsa.statespace.sarimax import SARIMAX
def ajustar(y, ordem=(0, 1, 1), exog=None):
    modelo = SARIMAX(y, exog=exog, order=ordem, seasonal_order=(0, 1, 1, 12))
    return modelo.fit(disp=False, maxiter=200)

for ordem in [(0, 1, 1), (1, 1, 0), (1, 1, 1)]:
    print(ordem, "AIC =", round(ajustar(log, ordem).aic, 1))

# %% e5_ar
arima = SARIMAX(log, order=(0, 1, 1)).fit(disp=False)     # sem a parte sazonal
sarima = ajustar(log)
for nome, m in {"ARIMA": arima, "SARIMA": sarima}.items():
    print(f"{nome:7s} MAE = {erros(teste, np.exp(m.forecast(12)))[0]:.1f}")

# %% e5_f
camp = serie["campanha"]                             # campanhas planejadas: conhecidas antes
sem = ajustar(log)
com = ajustar(log, exog=camp[:-12])
prev_sem = np.exp(sem.forecast(12))                  # desfaz o log
prev_com = np.exp(com.forecast(12, exog=camp[-12:]))
print("Efeito da campanha:", round(100 * (np.exp(com.params["campanha"]) - 1), 1), "%")
for nome, p in {"SARIMA": prev_sem, "SARIMA + campanha": prev_com}.items():
    print(f"{nome:18s} MAE={erros(teste, p)[0]:.1f}  MAPE={erros(teste, p)[2]:.1f}%")

# %% e5_ch
from statsmodels.stats.diagnostic import acorr_ljungbox
residuo = com.resid.iloc[13:]                        # os 13 primeiros só iniciam o modelo
print("Ljung-Box, valor p:", acorr_ljungbox(residuo, lags=[12])["lb_pvalue"].round(2).item())

# %% e5_pr
from prophet import Prophet
dados = serie.reset_index().rename(columns={"mes": "ds", "vendas_mil": "y"})  # nomes exigidos
def ajustar_prophet(d):
    m = Prophet(seasonality_mode="multiplicative", yearly_seasonality=True,
                weekly_seasonality=False, daily_seasonality=False)
    m.add_regressor("campanha")
    return m.fit(d)

prophet = ajustar_prophet(dados[:-12])
prev_prophet = prophet.predict(dados[-12:]).set_index("ds")["yhat"]
print(f"Prophet MAE={erros(teste, prev_prophet)[0]:.1f}  MAPE={erros(teste, prev_prophet)[2]:.1f}%")

# %% e5_g
def testar(prever, inicio=48):                       # janela expansível, 1 mês à frente
    e = [abs(vendas.iloc[i] - prever(i)) for i in range(inicio, len(vendas))]
    return f"{len(e)} previsões, MAE = {np.mean(e):.1f}"
def f_hw(i):
    return ExponentialSmoothing(vendas[:i], **op_hw).fit().forecast(1).iloc[0]
def f_sarima(i):
    m = ajustar(np.log(vendas[:i]), exog=camp[:i])
    return np.exp(m.forecast(1, exog=camp[i:i + 1]).iloc[0])
def f_prophet(i):
    return ajustar_prophet(dados[:i]).predict(dados[i:i + 1])["yhat"].iloc[0]

metodos = {"Ingenua sazonal": lambda i: vendas.iloc[i - 12], "Holt-Winters": f_hw,
           "Prophet + campanha": f_prophet, "SARIMA + campanha": f_sarima}
for nome, f in metodos.items():
    print(f"{nome:18s}", testar(f))

# %% e6_a
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
cred = pd.read_csv("crediario.csv")
x = ["atraso_dias", "renda_comprometida", "meses_cadastro"]
Xtr, Xte, ytr, yte = train_test_split(cred[x], cred["inadimplente"], test_size=0.3,
                                      stratify=cred["inadimplente"], random_state=42)
logit = LogisticRegression(C=1e6, max_iter=5000).fit(Xtr, ytr)   # C alto: sem penalização
print("Intercepto", logit.intercept_.round(2), "| Coeficientes", logit.coef_[0].round(3))

# %% e6_b
import numpy as np
for nome, b in zip(x, logit.coef_[0]):
    print(f"{nome:19s} razão de chances para +10: {np.exp(10 * b):.2f}")

# %% e6_c
from sklearn.metrics import confusion_matrix, precision_score, recall_score, accuracy_score
prob = logit.predict_proba(Xte)[:, 1]                # chance estimada de não pagar
for limiar in [0.5, 0.3, 0.2]:
    classe = (prob >= limiar).astype(int)
    vn, fp, fn, vp = confusion_matrix(yte, classe).ravel().tolist()
    print(f"{limiar}: VP={vp} FN={fn} FP={fp} VN={vn} | acuracia={accuracy_score(yte, classe):.2f}",
          f"precisao={precision_score(yte, classe):.2f} recall={recall_score(yte, classe):.2f}")

# %% e6_d
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
for k in [1, 5, 15, 45, 151]:
    knn = make_pipeline(StandardScaler(), KNeighborsClassifier(k)).fit(Xtr, ytr)
    print(f"K={k:3d}  treino={knn.score(Xtr, ytr):.2f}  teste={knn.score(Xte, yte):.2f}")

# %% e6_e
from sklearn.tree import DecisionTreeClassifier, export_text
clube = pd.read_csv("cancelamento.csv")
xc = ["meses_clube", "compras_mes", "dias_sem_comprar", "reclamacoes", "usa_app", "cupons_mes"]
Ctr, Cte, ctr, cte = train_test_split(clube[xc], clube["cancelou"], test_size=0.3,
                                      stratify=clube["cancelou"], random_state=42)
arvore = DecisionTreeClassifier(max_depth=2, min_samples_leaf=40, random_state=42).fit(Ctr, ctr)
print(export_text(arvore, feature_names=xc, show_weights=True, decimals=1))

# %% e6_f
from sklearn.naive_bayes import GaussianNB
from sklearn.svm import SVC
modelos = {"Logistica": logit,
           "KNN": make_pipeline(StandardScaler(), KNeighborsClassifier(45)),
           "Naive Bayes": GaussianNB(),
           "Arvore": DecisionTreeClassifier(max_depth=4, min_samples_leaf=40, random_state=42),
           "SVM": make_pipeline(StandardScaler(), SVC(kernel="linear", class_weight="balanced"))}
for nome, m in modelos.items():
    m.fit(Xtr, ytr)
    risco = m.decision_function(Xte) if nome == "SVM" else m.predict_proba(Xte)[:, 1]
    mais_arriscados = np.argsort(-risco, kind="stable")[:78]
    print(f"{nome:12s} achou {yte.values[mais_arriscados].sum()} maus pagadores entre os 78 de maior risco")

# %% e7_a
import pandas as pd
from sklearn.model_selection import train_test_split
clube = pd.read_csv("cancelamento.csv")
x = ["meses_clube", "compras_mes", "dias_sem_comprar", "reclamacoes", "usa_app", "cupons_mes"]
Xtr, Xte, ytr, yte = train_test_split(clube[x], clube["cancelou"], test_size=0.3,
                                      stratify=clube["cancelou"], random_state=42)
print("Cancelamentos:", round(100 * clube["cancelou"].mean(), 1), "% | teste:", len(yte), "clientes,", yte.sum(), "cancelam")

# %% e7_b
from sklearn.ensemble import RandomForestClassifier
floresta = RandomForestClassifier(n_estimators=300, min_samples_leaf=10, random_state=42).fit(Xtr, ytr)
imp = pd.Series(floresta.feature_importances_, index=x).sort_values(ascending=False)
print(imp.round(2).to_string())

# %% e7_c
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import recall_score, precision_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
for pesos in [None, "balanced"]:
    m = make_pipeline(StandardScaler(), LogisticRegression(class_weight=pesos)).fit(Xtr, ytr)
    c = m.predict(Xte)
    print(f"{str(pesos):9s} avisados={c.sum():3d} precisao={precision_score(yte, c):.2f} recall={recall_score(yte, c):.2f}")

# %% e7_d
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.neural_network import MLPClassifier
def esc(m): return make_pipeline(StandardScaler(), m)      # padroniza antes
modelos = {
    "Logistica": esc(LogisticRegression()), "KNN": esc(KNeighborsClassifier(45)), "Naive Bayes": GaussianNB(),
    "SVM": esc(SVC(kernel="linear", class_weight="balanced")),
    "Arvore": DecisionTreeClassifier(max_depth=4, min_samples_leaf=40, random_state=42),
    "Floresta": RandomForestClassifier(n_estimators=300, min_samples_leaf=10, random_state=42),
    "Boosting": GradientBoostingClassifier(n_estimators=100, max_depth=2, random_state=42),
    "Rede neural": esc(MLPClassifier((8,), alpha=1, max_iter=2000, random_state=42))}

# %% e7_d2
from sklearn.metrics import roc_auc_score
def risco(m, X):
    return m.predict_proba(X)[:, 1] if hasattr(m, "predict_proba") else m.decision_function(X)

for nome, m in modelos.items():
    p = pd.Series(risco(m.fit(Xtr, ytr), Xte))
    avisar = p.rank(method="first", ascending=False) <= 150   # os 150 de maior risco
    vp = (avisar.values & (yte.values == 1)).sum()
    print(f"{nome:12s} AUC={roc_auc_score(yte, p):.2f}  precisao={vp / 150:.2f}  recall={vp / yte.sum():.2f}")

# %% e7_e
for prof in [1, 2, 4, 6, 10, None]:
    a = DecisionTreeClassifier(max_depth=prof, random_state=42).fit(Xtr, ytr)
    tr, te = (roc_auc_score(y, a.predict_proba(X)[:, 1]) for X, y in [(Xtr, ytr), (Xte, yte)])
    print(f"profundidade={str(prof):4s} AUC treino={tr:.2f} fora do treino={te:.2f}")

# %% e7_f
from sklearn.model_selection import StratifiedKFold, cross_val_score
cv = StratifiedKFold(5, shuffle=True, random_state=42)
for nome, m in modelos.items():
    auc = cross_val_score(m, Xtr, ytr, cv=cv, scoring="roc_auc")
    print(f"{nome:11s} {auc.round(2)}  media={auc.mean():.3f} desvio={auc.std():.3f}")

# %% e7_g
from sklearn.linear_model import RidgeCV, LassoCV, LinearRegression
import numpy as np
lojas = pd.read_csv("lojas.csv"); lojas["shopping"] = (lojas["tipo_ponto"] == "shopping").astype(int)
xl = ["area_m2", "vagas", "fluxo_dia", "divulgacao_mil", "shopping", "idade_gerente", "dist_praia_km"]
Z = StandardScaler().fit_transform(lojas[xl]); y = lojas["faturamento_mil"]
tab = pd.DataFrame({"MQO": LinearRegression().fit(Z, y).coef_,
                    "Ridge": RidgeCV(np.logspace(-2, 3, 30)).fit(Z, y).coef_,
                    "Lasso": LassoCV(cv=5, random_state=42).fit(Z, y).coef_}, index=xl)
print(tab.round(1).to_string())

# %% e8_a
import pandas as pd, numpy as np, time
from sklearn.model_selection import train_test_split, GridSearchCV, RandomizedSearchCV, StratifiedKFold
from sklearn.ensemble import RandomForestClassifier
clube = pd.read_csv("cancelamento.csv")
x = ["meses_clube", "compras_mes", "dias_sem_comprar", "reclamacoes", "usa_app", "cupons_mes"]
Xtr, Xte, ytr, yte = train_test_split(clube[x], clube["cancelou"], test_size=0.3,
                                      stratify=clube["cancelou"], random_state=42)
cv = StratifiedKFold(5, shuffle=True, random_state=42)

# %% e8_b
grade = {"max_depth": [3, 6, 9, None], "min_samples_leaf": [5, 20, 50], "max_features": [1, 2, 4]}
rf = RandomForestClassifier(n_estimators=100, random_state=42)
gs = GridSearchCV(rf, grade, cv=cv, scoring="roc_auc", n_jobs=-1).fit(Xtr, ytr)
rs = RandomizedSearchCV(rf, grade, n_iter=10, cv=cv, scoring="roc_auc", random_state=42, n_jobs=-1).fit(Xtr, ytr)
print("Grade:     36 combinações", gs.best_params_, round(gs.best_score_, 3))
print("Aleatória: 10 combinações", rs.best_params_, round(rs.best_score_, 3))

# %% e8_c
import statsmodels.formula.api as smf
lojas = pd.read_csv("lojas.csv")
formulas = {"A": "faturamento_mil ~ divulgacao_mil",
            "B": "faturamento_mil ~ divulgacao_mil + fluxo_dia + area_m2 + tipo_ponto",
            "C": "faturamento_mil ~ divulgacao_mil + fluxo_dia + area_m2 + tipo_ponto + idade_gerente + dist_praia_km + vagas"}
for nome, f in formulas.items():
    m = smf.ols(f, lojas).fit()
    print(f"{nome}: AIC={m.aic:.1f}  BIC={m.bic:.1f}")

# %% e8_d
from sklearn.model_selection import cross_val_predict
prob = cross_val_predict(gs.best_estimator_, Xtr, ytr, cv=cv, method="predict_proba")[:, 1]
def custo(y, p, limiar, fn=500, fp=50):
    aviso = p >= limiar
    return fn * ((y == 1) & ~aviso).sum() + fp * ((y == 0) & aviso).sum()
limiares = np.arange(0.02, 0.61, 0.01)
melhor = min(limiares, key=lambda l: custo(ytr, prob, l))
ptest = gs.best_estimator_.predict_proba(Xte)[:, 1]
print("Limiar de menor custo no treino:", round(melhor, 2))
for l in [0.5, melhor]:
    print(f"Teste, limiar {l:.2f}: custo = {custo(yte, ptest, l)} reais", "| avisados:", (ptest >= l).sum())
print(f"Sem ação: {500 * yte.sum()} reais")

# %% e8_e
from scipy.spatial.distance import cityblock, euclidean, chebyshev, minkowski
a, b = [1, 2], [4, 6]
print("Manhattan", cityblock(a, b), "| Euclidiana", euclidean(a, b))
print("Chebyshev", chebyshev(a, b), "| Minkowski (p=3)", round(minkowski(a, b, 3), 2))

# %% e8_f
from sklearn.neighbors import NearestNeighbors
rfv = pd.read_csv("clientes_rfv.csv").set_index("cliente")
z = (rfv - rfv.mean()) / rfv.std()                    # mesma escala para as três variáveis
melhor_cliente = rfv["valor_ano"].idxmax()
dist, pos = NearestNeighbors(n_neighbors=4).fit(z.values).kneighbors(z.loc[[melhor_cliente]].values)
print(rfv.iloc[pos[0]].assign(distancia=dist[0].round(2)).to_string())
