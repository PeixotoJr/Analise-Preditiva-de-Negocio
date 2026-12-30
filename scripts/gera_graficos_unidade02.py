"""Unidade II: dados dos gráficos (pgfplots) e números de apoio. Executar na raiz, depois de executa_codigos.py"""
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from sklearn.linear_model import LinearRegression, Ridge, LogisticRegression, lasso_path
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_predict
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_curve, roc_auc_score
S = "unidades/unidade_02_modelagem_supervisionada/slides/dados/"
def g(nome, **c): pd.DataFrame(c).round(4).to_csv(S + nome + ".dat", sep=" ", index=False)

# Encontro 3: mesma divisão dos slides
amb = {}; import os; os.chdir("datasets")
import contextlib, io, sys; sys.path.insert(0, "../scripts")
from executa_codigos import celulas
CEL = celulas()
def roda(enc, letras):
    d = {}
    with contextlib.redirect_stdout(io.StringIO()):
        for l in letras.split(): exec(CEL[f"{enc}_{l}"], d)
    return d
e3, e4, e5, e6, e7, e8 = roda("e3", "a b c d e f"), roda("e4", "a b c"), roda("e5", "a b c d id e ar f ch pr"), roda("e6", "a b c"), roda("e7", "a b c d d2 g"), roda("e8", "a b d")
lojas = pd.read_csv("lojas.csv"); os.chdir("..")
tr, te = e3["treino"], e3["teste"]
g("disp", x=tr.divulgacao_mil, y=tr.faturamento_mil)
pB = e3["multipla"].predict(te[e3["colunas"]]); g("obsprev", x=te.faturamento_mil, y=pB)
print("corr div-fluxo", tr.divulgacao_mil.corr(tr.fluxo_dia).round(2), "div range", tr.divulgacao_mil.min(), tr.divulgacao_mil.max())
dum = te.faturamento_mil - tr.faturamento_mil.mean(); print("media treino", tr.faturamento_mil.mean().round(1), "MAE media", dum.abs().mean().round(1), "RMSE", (dum**2).mean()**.5)
print("treino B: MAE", (tr.faturamento_mil - e3["multipla"].predict(tr[e3["colunas"]])).abs().mean().round(1))
ex = te.iloc[0]; print("exemplo", ex.to_dict(), "prev", pB[0].round(1))
xs, ys = np.arange(1, 6), np.array([12, 15, 19, 22, 27]); b = np.polyfit(xs, ys, 1); print("5 pontos", b, ys - np.polyval(b, xs), "SQ", ((ys - np.polyval(b, xs))**2).sum(), "R2", 1 - ((ys - np.polyval(b, xs))**2).sum() / ((ys - ys.mean())**2).sum())

# Encontro 4
r = np.random.default_rng(7); f = r.uniform(80, 320, 70)
g("resid", x=f, ok=r.normal(0, 18, 70), curva=(f - 200)**2 / 260 - 18 + r.normal(0, 9, 70), funil=r.normal(0, 1, 70) * (f - 60) / 6)
g("colin", x=lojas.area_m2, y=lojas.vagas); print("corr area-vagas", lojas.area_m2.corr(lojas.vagas).round(3))
L = lojas.assign(shopping=(lojas.tipo_ponto == "shopping") * 1); x = ["area_m2", "vagas", "fluxo_dia", "divulgacao_mil", "shopping"]
print("coef com vagas", LinearRegression().fit(L[x], L.faturamento_mil).coef_.round(3), "sem", LinearRegression().fit(L[[c for c in x if c != "vagas"]], L.faturamento_mil).coef_.round(3))
i = r.permutation(120)
for m in (i[:60], i[60:]): print("  metade", LinearRegression().fit(L.iloc[m][x], L.iloc[m].faturamento_mil).coef_.round(2))
Z = StandardScaler().fit_transform(L[x]); al = np.logspace(-1, 3, 30); co = np.array([Ridge(a).fit(Z, L.faturamento_mil).coef_ for a in al])
g("ridge", a=al, area=co[:, 0], vagas=co[:, 1], fluxo=co[:, 2], div=co[:, 3], shop=co[:, 4])
v = e4["vendas"]; p = e4["partes"]; t = np.arange(1, 73)
g("vendas", t=t, y=v.values); tend = p.trend.values; k = ~np.isnan(tend)
g("tend", t=t[k], y=tend[k]); g("saz", t=np.arange(1, 13), y=p.seasonal.values[:12] * 100); g("resto", t=t[k], y=p.resid.values[k] * 100)
print("sazonal", (p.seasonal.values[:12]).round(3), "tend ini/fim", tend[k][[0, -1]].round(1), "resid", np.nanmin(p.resid).round(3), np.nanmax(p.resid).round(3), "anuais", v.resample("YE").mean().round(1).tolist())
from statsmodels.tsa.stattools import acf, pacf
g("acf", k=np.arange(1, 25), y=acf(v, nlags=24)[1:]); dl = np.log(v).diff(12).dropna(); g("acfd", k=np.arange(1, 25), y=acf(dl, nlags=24)[1:])
r = np.random.default_rng(3); a = 100 + 2.0 * np.arange(48) + r.normal(0, 6, 48); c = 50 + 1.2 * np.arange(48) + r.normal(0, 4, 48)
print("espuria nivel", np.corrcoef(a, c)[0, 1].round(3), "dif", np.corrcoef(np.diff(a), np.diff(c))[0, 1].round(3)); g("esp", t=np.arange(1, 49), a=a, c=c); g("espd", a=np.diff(a), c=np.diff(c))
VG, MQ, UV = np.log10(3), np.log10(6001), np.log10(31)
print("artigo t", 12.19 + 8.895 * VG + 9.66 * MQ - 4.751 * UV - 12.409, "coef", 10**(3.36 + .58 * VG + .67 * MQ - .06 * UV - .35), "R2 anova", 12.70 / 13.73, "aj", 1 - (1 - .925) * 215 / 209)

g("pacf", k=np.arange(1, 25), y=pacf(v, nlags=24, method="ywm")[1:])

# Encontro 5
q = np.arange(61, 73); g("prev", t=q, real=e5["teste"].values, ing=e5["ingenua"].values, mm=e5["media3"].values, ses=e5["simples"].values, holt=e5["holt"].values, saz=e5["sazonal"].values, hw=e5["hw"].values, sar=e5["prev_com"].values, pro=e5["prev_prophet"].values, arima=np.exp(e5["arima"].forecast(12)).values)
print("teste", e5["teste"].tolist(), "\nHW", e5["hw"].round(0).tolist(), "\nSARcamp", e5["prev_com"].round(0).tolist(), "camp", e5["camp"][-12:].tolist())
print("alphas HW", {k: np.round(v, 3) for k, v in e5["modelo_hw"].params.items() if k.startswith("smoothing")}, "total real", e5["teste"].sum(), e5["prev_com"].sum(), "ult", e5["treino"].iloc[-3:].tolist(), "media3", e5["media3"].iloc[0])
s = np.array([20, 24, 22, 30, 26, 28]); 
for alfa in (.2, .5, .8):
    n = [20.0]
    for w in s: n.append(alfa * w + (1 - alfa) * n[-1])
    print("SES", alfa, np.round(n, 2))
aux = np.log(v); g("dif", t=t[12:], y=(aux.diff(12).dropna().values) * 100); from statsmodels.tsa.stattools import adfuller
print("adf dlog12", adfuller(aux.diff(12).dropna())[1], "adf dd12", adfuller(aux.diff(12).diff().dropna())[1])

# Encontro 6
pr, yt = e6["prob"], e6["yte"].values; b = np.arange(0, 1.01, .1)
g("histp", x=b[:-1] * 100 + 5, pagou=np.histogram(pr[yt == 0], b)[0], nao=np.histogram(pr[yt == 1], b)[0]); print("prob max", pr.max(), "base taxa", yt.mean(), len(yt), "auc", roc_auc_score(yt, pr))
z = lambda a, c, m: float(1 / (1 + np.exp(-(e6["logit"].intercept_[0] + np.dot(e6["logit"].coef_[0], [a, c, m]))))); print("clientes", z(5, 20, 36), z(30, 50, 12), z(60, 60, 6))
P = np.array([[1, 2], [2, 1], [2, 3], [5, 4], [6, 5], [4, 6], [5, 2]]); q0 = np.array([4, 3]); print("knn", np.linalg.norm(P - q0, axis=1).round(2))

# Encontro 7
Xtr, Xte, ytr, yte = (e7[k] for k in ("Xtr", "Xte", "ytr", "yte"))
for nome, m in e7["modelos"].items():
    pp = e7["risco"](m, Xte); fpr, tpr, _ = roc_curve(yte, pp); ii = np.unique(np.linspace(0, len(fpr) - 1, 60).astype(int)); g("roc_" + nome.split()[0].lower(), x=fpr[ii], y=tpr[ii])
prof = np.arange(1, 15); cur = [(roc_auc_score(ytr, a.predict_proba(Xtr)[:, 1]), roc_auc_score(ytr, cross_val_predict(DecisionTreeClassifier(max_depth=d, random_state=42), Xtr, ytr, cv=StratifiedKFold(5, shuffle=True, random_state=42), method="predict_proba")[:, 1])) for d in prof for a in [DecisionTreeClassifier(max_depth=d, random_state=42).fit(Xtr, ytr)]]
g("prof", d=prof, tr=[c[0] for c in cur], va=[c[1] for c in cur]); print("prof", np.round(cur, 2).tolist())
r = np.random.default_rng(11); xa = np.sort(r.uniform(24, 34, 14)); fun = lambda t: 60 + 45 / (1 + np.exp(-(t - 29) * 1.1)); ya = fun(xa) + r.normal(0, 5, 14); xv = r.uniform(24.3, 33.7, 14); yv = fun(xv) + r.normal(0, 5, 14)
u = lambda t: (t - 29) / 5; gx = np.linspace(xa.min(), xa.max(), 120); C = {"x": gx}
for d in (1, 3, 11): C[f"g{d}"] = np.polyval(np.polyfit(u(xa), ya, d), u(gx))
g("pol", **C); g("polp", x=xa, y=ya); g("polv", x=xv, y=yv)
er = [[np.sqrt(np.mean((yy - np.polyval(np.polyfit(u(xa), ya, d), u(xx)))**2)) for xx, yy in ((xa, ya), (xv, yv))] for d in range(1, 12)]; print("poli", np.round(er, 1).tolist())
xl = e7["xl"]; Zl, yl = e7["Z"], e7["y"]; a_, c_, _ = lasso_path(Zl, yl - yl.mean(), alphas=np.logspace(-1, 1.7, 30)); g("lasso", a=a_, **{f"c{i}": c_[i] for i in range(7)})
# Vazamento: escolher variáveis antes de dividir (dados sem relação nenhuma)
from sklearn.feature_selection import SelectKBest, f_classif; from sklearn.model_selection import cross_val_score
VA, VB = [], []
for k in range(30):
    r = np.random.default_rng(k); XX = r.normal(size=(100, 1000)); yy = r.integers(0, 2, 100); cv = StratifiedKFold(5, shuffle=True, random_state=k)
    VA.append(cross_val_score(LogisticRegression(), SelectKBest(f_classif, k=20).fit_transform(XX, yy), yy, cv=cv).mean())
    VB.append(cross_val_score(make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression()), XX, yy, cv=cv).mean())
print("vazamento, média de 30 repetições", round(np.mean(VA), 2), "pipeline", round(np.mean(VB), 2))

# Encontro 8
lim = np.arange(.02, .61, .01); cu = [e8["custo"](e8["ytr"], e8["prob"], l) / 1000 for l in lim]; g("custo", l=lim, c=cu); print("custo treino min", min(cu), "0.5:", cu[48], "n tr", len(ytr), "cancelam", ytr.sum())
pt, yy = e8["ptest"], e8["yte"].values
for l in (.5, float(e8["melhor"]), .05): av = pt >= l; print("lim", round(l, 2), "VP", ((yy == 1) & av).sum(), "FN", ((yy == 1) & ~av).sum(), "FP", ((yy == 0) & av).sum(), "VN", ((yy == 0) & ~av).sum())
print("p teorico", 50 / 550)
# Intervalo de previsão (encontro 5)
fc = e5["com"].get_forecast(12, exog=e5["camp"][-12:].values.reshape(-1, 1)).conf_int(alpha=.2); g("faixa", t=q, lo=np.exp(np.asarray(fc)[:, 0]), hi=np.exp(np.asarray(fc)[:, 1]))
rr = e5["teste"].values; print("faixa", np.exp(np.asarray(fc)).round(0)[[0, 11]].tolist(), "dentro", ((rr >= np.exp(np.asarray(fc)[:, 0])) & (rr <= np.exp(np.asarray(fc)[:, 1]))).sum())
# ACF e PACF da série diferenciada, e componentes do Prophet (encontro 5)
zz = e5["z"]; g("acfz", k=np.arange(1, 17), y=acf(zz, nlags=16)[1:]); g("pacfz", k=np.arange(1, 17), y=pacf(zz, nlags=16, method="ywm")[1:])
comp = e5["prophet"].predict(e5["dados"]); g("protend", t=t, y=comp["trend"]); g("prosaz", t=np.arange(1, 13), y=100 * comp["yearly"].values[:12])
print("Prophet tendência", comp["trend"].iloc[[0, -1]].round(0).tolist(), "estação", (100 * comp["yearly"].values[:12]).round(0).tolist(), "prev", e5["prev_prophet"].round(0).tolist())
print("ACF z", acf(zz, nlags=16).round(2).tolist())
# Fronteira da logística (encontro 6), para 24 meses de cadastro
b0, b1 = e6["logit"].intercept_[0], e6["logit"].coef_[0]; xt = e6["Xte"]
for n in (0, 1): g(f"front{n}", x=xt.atraso_dias[yt == n], y=xt.renda_comprometida[yt == n])
for p_ in (.5, .3): print("fronteira p", p_, "renda =", round((np.log(p_ / (1 - p_)) - b0 - 24 * b1[2]) / b1[1], 1), "-", round(b1[0] / b1[1], 2), "* atraso")
