"""Dados que os laboratórios H01 a H05 usam prontos (os cálculos leves são feitos no próprio HTML).
Executar na raiz, depois de gera_bases_unidade02.py: python scripts/gera_dados_labs_unidade02.py"""
import json, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from sklearn.model_selection import KFold, TimeSeriesSplit, train_test_split
from sklearn.neighbors import KNeighborsRegressor
from statsmodels.stats.diagnostic import acorr_ljungbox
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from statsmodels.tsa.statespace.sarimax import SARIMAX
def grava(nome, d): json.dump(d, open(f"fontes_lab/dados/{nome}.json", "w"), separators=(",", ":"), ensure_ascii=False)
lista = lambda v, c=1: [round(float(k), c) for k in v]

# H01 e H02: lojas. Mesma limpeza e mesma divisão do encontro 3
COL = ["divulgacao_mil", "fluxo_dia", "area_m2", "shopping", "vagas", "idade_gerente", "dist_praia_km"]
b = pd.read_csv("datasets/lojas_bruta.csv").drop_duplicates(); b["tipo_ponto"] = b.tipo_ponto.str.strip().str.lower()
b.loc[b.faturamento_mil > 1000, "faturamento_mil"] /= 10; b["shopping"] = (b.tipo_ponto == "shopping").astype(int)
tr, te = train_test_split(b, test_size=.3, random_state=42); med = tr.fluxo_dia.median()
grava("lojas_divididas", {n: {"loja": d.loja.tolist(), "y": lista(d.faturamento_mil), "x": {c: lista(d.fillna({"fluxo_dia": med})[c]) for c in COL}} for n, d in (("treino", tr), ("teste", te))})
l = pd.read_csv("datasets/lojas.csv"); l["shopping"] = (l.tipo_ponto == "shopping").astype(int)
r = np.random.default_rng(7); r.uniform(80, 320, 70); [r.normal(0, 1, 70) for _ in range(3)]; ordem = r.permutation(120).tolist()   # as mesmas metades do encontro 4
grava("lojas", {"ordem": ordem, "y": lista(l.faturamento_mil), "x": {c: lista(l[c]) for c in COL[:5]}})

# H03 a H05: vendas mensais
s = pd.read_csv("datasets/vendas_mensais.csv", index_col="mes", parse_dates=True).asfreq("MS"); v, camp = s.vendas_mil, s.campanha
X = np.arange(72).reshape(-1, 1); esq = {}
for nome, cv in {"embaralhada": KFold(5, shuffle=True, random_state=42), "temporal": TimeSeriesSplit(5)}.items():
    esq[nome] = []
    for a, t in cv.split(X):
        p = KNeighborsRegressor(2).fit(X[a], v.iloc[a]).predict(X[t]); esq[nome].append({"treino": a.tolist(), "teste": t.tolist(), "prev": lista(p, 2)})
hw = lambda y, h: ExponentialSmoothing(y, trend="add", seasonal="mul", seasonal_periods=12, initialization_method="estimated").fit().forecast(h)
grava("vendas", {"v": lista(v), "camp": camp.tolist(), "esquemas": esq, "hw12": lista(hw(v[:60], 12), 2), "hw1": [round(float(hw(v[:i], 1).iloc[0]), 2) for i in range(48, 72)]})
log, real, tab = np.log(v[:60]), v[60:], {}
for p in range(3):
    for q in range(3):
        for P in range(2):
            for Q in range(2):
                for e in (0, 1):
                    m = SARIMAX(log, exog=camp[:60] if e else None, order=(p, 1, q), seasonal_order=(P, 1, Q, 12)).fit(disp=False, maxiter=300)
                    f = m.get_forecast(12, exog=camp[60:] if e else None); ic = np.exp(f.conf_int(alpha=.2)); y = np.exp(f.predicted_mean)
                    tab[f"{p}{q}{P}{Q}{e}"] = {"aic": round(m.aic, 1), "mae": round(float((real - y).abs().mean()), 1), "lb": round(float(acorr_ljungbox(m.resid.iloc[13:], lags=[12]).lb_pvalue.iloc[0]), 2), "prev": lista(y), "inf": lista(ic.iloc[:, 0]), "sup": lista(ic.iloc[:, 1])}
grava("sarima", tab); print("dados dos laboratórios gravados")
if __name__ == "__main__":
    for e in "01": print(sorted([(t["aic"], k, t["mae"], t["lb"]) for k, t in tab.items() if k[-1] == e])[:6])
    print("embaralhada x temporal", {n: round(np.mean([np.abs(v.iloc[f["teste"]].values - f["prev"]).mean() for f in fs]), 1) for n, fs in esq.items()})
