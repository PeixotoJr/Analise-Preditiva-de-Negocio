"""Confere os laboratórios H01 a H16 com o Python: abre cada HTML, mexe nos controles, lê o resultado na tela e compara
com a mesma conta refeita aqui, a partir dos CSV. Na raiz: python scripts/confere_laboratorios.py [H06 H13 ...]
Requer playwright (com chromium), pandas, scikit-learn, statsmodels, scipy e mlxtend."""
import glob, os, re, sys, warnings; warnings.filterwarnings("ignore"); warnings.simplefilter = lambda *a, **k: None
import numpy as np, pandas as pd
from playwright.sync_api import sync_playwright
from scipy.cluster.hierarchy import fcluster, linkage
from sklearn.cluster import DBSCAN, KMeans
from sklearn.decomposition import PCA
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.linear_model import LinearRegression, LogisticRegression, Ridge
from sklearn.metrics import confusion_matrix, pairwise_distances, roc_auc_score, silhouette_samples, silhouette_score
from sklearn.model_selection import KFold, StratifiedKFold, cross_val_predict, cross_val_score, train_test_split
from sklearn.neighbors import KNeighborsClassifier, LocalOutlierFactor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
D = "datasets/"; so = [a.upper() for a in sys.argv[1:]]; res = []
def numeros(t): return [(float(n.replace(".", "").replace(",", ".").replace("−", "-")), len(n.split(",")[1]) if "," in n else 0)
                        for n in re.findall(r"[−-]?(?:\d{1,3}(?:\.\d{3})+|\d+)(?:,\d+)?", t.replace("−R$ ", "−").replace("R$ ", ""))]
class Lab:
    def __init__(s, nav, cod):
        s.cod = cod; s.pg = nav.new_page(viewport={"width": 1200, "height": 900}); s.erros = []; s.pg.on("pageerror", lambda e: s.erros.append(str(e)))
        s.pg.goto("file://" + os.path.abspath(glob.glob(f"unidades/*/laboratorios/{cod.lower()}_*.html")[0])); s.pg.wait_for_timeout(300)
    def poe(s, **c):                                  # muda controles deslizantes, listas e caixas pelo id
        for i, v in c.items(): s.pg.evaluate("""([i,v])=>{const e=document.getElementById(i);if(e.type==='checkbox'){if(e.checked!==v)e.click();return}
            e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}""", [i, v])
    def marca(s, sel, quais):                         # deixa marcadas só as caixas das posições dadas
        s.pg.evaluate("([q,l])=>document.querySelectorAll(q).forEach((e,i)=>{if(e.checked!==l.includes(i))e.click()})", [sel, list(quais)])
    def texto(s, i): return s.pg.inner_text("#" + i)
    def igual(s, o_que, i, esperados, pos=None, margem=0):   # compara os números do elemento i (ou só as posições pos) com os esperados
        n = numeros(s.texto(i)); esperados = np.atleast_1d(esperados).astype(float); pos = range(len(esperados)) if pos is None else np.atleast_1d(pos)
        for p, e in zip(pos, esperados):
            v, c = n[p] if p < len(n) and p >= -len(n) else (np.nan, 0); ok = abs(v - e) <= max(.5 * 10 ** -c + 1e-6, margem); res.append(ok)
            if not ok: print(f"   DIFERENTE {s.cod} {o_que}: tela {v}, Python {e:.5g}")
        s.feitos = getattr(s, "feitos", 0) + len(esperados)
def lojas():
    b = pd.read_csv(D + "lojas_bruta.csv").drop_duplicates(); b["tipo_ponto"] = b.tipo_ponto.str.strip().str.lower(); b.loc[b.faturamento_mil > 1000, "faturamento_mil"] /= 10
    b["shopping"] = (b.tipo_ponto == "shopping").astype(int); tr, te = train_test_split(b, test_size=.3, random_state=42); med = tr.fluxo_dia.median()
    return tr.fillna({"fluxo_dia": med}), te.fillna({"fluxo_dia": med})
CL = ["meses_clube", "compras_mes", "dias_sem_comprar", "reclamacoes", "usa_app", "cupons_mes"]
def clube():
    c = pd.read_csv(D + "cancelamento.csv"); return train_test_split(c[CL], c.cancelou, test_size=.3, stratify=c.cancelou, random_state=42)
def crediario():
    c = pd.read_csv(D + "crediario.csv"); x = [k for k in c.columns if k not in ("cliente", "inadimplente")]; return x, train_test_split(c[x], c.inadimplente, test_size=.3, stratify=c.inadimplente, random_state=42)
logit = lambda: make_pipeline(StandardScaler(), LogisticRegression())
def vendas(): return pd.read_csv(D + "vendas_mensais.csv", index_col="mes", parse_dates=True).asfreq("MS")

def h01(L):
    x, y = np.array([1, 2, 3, 4, 5]), np.array([12, 15, 19, 22, 27.]); r = LinearRegression().fit(x[:, None], y)
    L.pg.click("#melhor"); L.igual("menor soma de quadrados", "sq", ((y - r.predict(x[:, None])) ** 2).sum())
    for v in (60, 27, 40): y[4] = v; r.fit(x[:, None], y); L.poe(y5=v); L.igual("inclinação com valor estranho", "inc", r.coef_[0]); L.igual("MAE", "mae2", np.abs(y - r.predict(x[:, None])).mean())
    tr, te = lojas(); C = ["divulgacao_mil", "fluxo_dia", "area_m2", "shopping", "vagas", "idade_gerente", "dist_praia_km"]
    for q in ([0], [0, 1, 2, 3], range(7), [2, 4]):
        L.marca("#vars input", q); c = [C[i] for i in q]; m = LinearRegression().fit(tr[c], tr.faturamento_mil); L.igual(f"MAE no teste {len(c)} variáveis", "mae", np.abs(te.faturamento_mil - m.predict(te[c])).mean())
def h02(L):
    l = pd.read_csv(D + "lojas.csv"); l["shopping"] = (l.tipo_ponto == "shopping").astype(int); y = l.faturamento_mil; C = ["area_m2", "vagas", "fluxo_dia", "divulgacao_mil", "shopping"]
    from statsmodels.stats.outliers_influence import variance_inflation_factor as vif
    X = np.c_[np.ones(len(l)), l[C]]; m = LinearRegression().fit(l[C], y); t = L.pg.eval_on_selector_all("#tv tr", "r=>r.map(x=>[x.cells[1].innerText,x.cells[2].innerText])")
    for i, (a, b) in enumerate(t):
        for o, v, e in (("VIF", a, vif(X, i + 1)), ("coeficiente", b, m.coef_[i])):
            n, c = numeros(v)[0]; ok = abs(n - e) <= .5 * 10 ** -c + 1e-6; res.append(ok); L.feitos = getattr(L, "feitos", 0) + 1
            if not ok: print("   DIFERENTE H02", o, C[i], n, e)
    Z = StandardScaler().fit_transform(l[C])
    for p in (-10, 10, 20): L.poe(alfa=p); L.igual(f"Ridge alfa 10^{p / 10}", "t4", Ridge(alpha=10 ** (p / 10)).fit(Z, y).coef_)
def h03(L):
    from statsmodels.tsa.seasonal import seasonal_decompose
    s = vendas().vendas_mil; ix = seasonal_decompose(s, model="multiplicative").seasonal
    for a, b in ((10, 9), (11, 8), (0, 11)):
        L.poe(ma=a, mb=b); t = L.pg.eval_on_selector_all("#t3 tr", "r=>r.map(x=>[...x.cells].slice(1).map(c=>c.innerText).join(' '))")
        for q, k in zip(t, (a, b)):
            n = numeros(q); e = [n[0][0], ix.iloc[k], n[0][0] / ix.iloc[k]]; ok = abs(n[1][0] - e[1]) < 6e-4 and abs(n[2][0] - e[2]) < .6 and round(n[0][0], 1) in s.round(1).values; res.append(ok); L.feitos = getattr(L, "feitos", 0) + 1
            if not ok: print("   DIFERENTE H03", q, e)
def h04(L):
    s = vendas().vendas_mil; y, te = s.values, s.values[60:]; mae = lambda p: np.abs(te - p).mean()
    x = np.array([20, 24, 22, 30, 26, 28.])
    for a in (.2, .5, .8):
        p = [x[0]]; [p.append(a * v + (1 - a) * p[-1]) for v in x[1:]]; L.poe(alfa=a); L.igual(f"suavização alfa {a}", "t1", p, range(6, 12))
    L.poe(met="saz"); L.igual("ingênua sazonal", "mae", mae(y[48:60]))
    for j in (3, 6, 12): L.poe(met="mm", jan=j); L.igual(f"média móvel {j}", "mae", mae(y[60 - j:60].mean()))
    from statsmodels.tsa.holtwinters import ExponentialSmoothing
    L.poe(met="hw"); L.igual("Holt-Winters", "mae", mae(ExponentialSmoothing(s[:60], trend="add", seasonal="mul", seasonal_periods=12).fit().forecast(12).values))
def h05(L):                                           # o ajuste do SARIMA para em pontos um pouco diferentes conforme o processador: AIC com margem de 1,5 e MAE, de 10%
    from statsmodels.tsa.statespace.sarimax import SARIMAX
    from statsmodels.tsa.stattools import acf
    s = vendas(); y = np.log(s.vendas_mil); a = acf(s.vendas_mil[:60], nlags=12, fft=False); L.igual("ACF das vendas", "l4", a[[1, 2, 12]], [3, 4, 5])
    L.poe(tlog=True, t1=True, t12=True); a = acf(y[:60].diff().diff(12).dropna(), nlags=12, fft=False); L.igual("ACF transformada", "l4", a[[1, 2, 12]], [3, 4, 5])
    for (p, q, P, Q), c in (((0, 1, 0, 1), False), ((0, 1, 0, 1), True), ((1, 1, 0, 1), True), ((1, 0, 0, 0), False)):
        X = s[["campanha"]] if c else None; m = SARIMAX(y[:60], exog=None if X is None else X[:60], order=(p, 1, q), seasonal_order=(P, 1, Q, 12)).fit(disp=False, maxiter=200)
        L.poe(sp=p, sq=q, sP=P, sQ=Q, camp=c); f = np.exp(m.forecast(12, exog=None if X is None else X[60:])); L.igual(f"SARIMA {p}{q}{P}{Q} AIC", "aic", m.aic, margem=1.5); L.igual(f"SARIMA {p}{q}{P}{Q} MAE", "mae", e := np.abs(s.vendas_mil[60:] - f).mean(), margem=.1 * e)
def h06(L):
    x, (a, b, ya, yb) = crediario(); p = LogisticRegression(C=1e6, max_iter=5000).fit(a, ya).predict_proba(b)[:, 1]          # sem penalização, como no encontro 6
    for l in (.5, .3, .15):
        L.poe(lim=l); vn, fp, fn, vp = confusion_matrix(yb, p >= l).ravel()
        for i, v in dict(vn=vn, fp=fp, fn=fn, vp=vp, mpr=100 * vp / (vp + fp), mre=100 * vp / (vp + fn)).items(): L.igual(f"limiar {l} {i}", i, v)
    a, b, ya, yb = clube(); y = yb.values; p = logit().fit(a, ya).predict_proba(b)[:, 1]
    for n in (100, 150, 300): L.poe(mod="Logistica", mod2="", av=n); L.igual(f"avisados {n}", "l2", y[np.argsort(-p, kind="stable")[:n]].sum(), 1)
    for ofe, ef, v in ((20, 30, 300), (20, 30, 500), (20, 40, 300), (10, 20, 300)):
        k = ofe / (ef / 100 * v); o = p >= k; L.poe(**{"of": ofe, "ef": ef, "vr": v}); L.igual(f"modelo no equilíbrio {ofe}/{ef}/{v}", "t4", [o.sum(), y[o].sum(), ef / 100 * v * y[o].sum() - ofe * o.sum()], [-3, -2, -1])
def h07(L):
    x, (a, b, ya, yb) = crediario(); c = ["atraso_dias", "renda_comprometida"]; ks = L.pg.evaluate("()=>{const e=document.getElementById('k2');return +e.max+1}")
    for i in (0, 5, 12):
        L.poe(k2=i); t = L.texto("ok2"); k = int(numeros(t)[0][0]); m = make_pipeline(StandardScaler(), KNeighborsClassifier(k)).fit(a[c], ya); L.igual(f"KNN K={k} treino", "atr", 100 * m.score(a[c], ya)); L.igual(f"KNN K={k} teste", "ate", 100 * m.score(b[c], yb))
    a, b, ya, yb = clube(); g = lambda y: 2 * y.mean() * (1 - y.mean())
    for v, k in (("dias_sem_comprar", 44), ("reclamacoes", 1)):
        L.poe(**{"var": v}); L.poe(cor=k); s = a[v] > k; t = L.texto("t3"); L.igual(f"divisão {v}", "t3", [(~s).sum(), 100 * ya[~s].mean(), g(ya[~s]), s.sum(), 100 * ya[s].mean(), g(ya[s])], range(6))
def h08(L):
    a, b, ya, yb = clube(); cv = StratifiedKFold(5, shuffle=True, random_state=42)
    for d in (1, 4, 8): L.poe(cx=d - 1); L.igual(f"árvore profundidade {d}, validação", "av", roc_auc_score(ya, cross_val_predict(DecisionTreeClassifier(max_depth=d, random_state=42), a, ya, cv=cv, method="predict_proba")[:, 1]))
    L.poe(ord=5) if L.pg.query_selector("#rd") is None else L.poe(rd=5); m = {"Logistica": logit(), "Floresta": RandomForestClassifier(300, min_samples_leaf=10, random_state=42, n_jobs=-1)}
    L.igual("simulados: logística e floresta", "t3", np.r_[tuple(np.r_[s, s.mean()] for s in (cross_val_score(k, a, ya, cv=cv, scoring="roc_auc") for k in m.values()))], [0, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12])
def h09(L):
    r = pd.read_csv(D + "clientes_rfv.csv").set_index("cliente"); Z = StandardScaler().fit_transform(r); X = r.values
    q = (X[0] - X[1]) ** 2; L.igual("peso de cada variável", "leg", 100 * q / q.sum())
    e = np.sort(pairwise_distances(X[:1], X)[0])[1:5]; L.igual("vizinhos sem ajuste", "t2b", e, [4, 9, 14, 19])
    v, C = np.array([30, 15, 45.]), np.array([[10, 5, 15], [100, 50, 150], [45, 30, 25], [20, 15, 85.]]); n = np.linalg.norm
    L.igual("municípios: euclidiana e cosseno", "t3", np.ravel([[n(v - k), v @ k / n(v) / n(k)] for k in C]), [3, 4, 8, 9, 13, 14, 18, 19])
def h10(L):
    r = pd.read_csv(D + "clientes_rfv.csv").set_index("cliente"); Z = StandardScaler().fit_transform(r); I = {}
    for k in range(2, 9): m = KMeans(k, n_init=10, random_state=42).fit(Z); I[k] = m.inertia_; L.poe(dk=k); L.igual(f"K={k} inércia e silhueta", "cam", [m.inertia_, silhouette_score(Z, m.labels_)], [2, 3])
    for k in (3, 4, 5):
        L.poe(k=k); g = KMeans(k, n_init=10, random_state=42).fit_predict(Z); t = r.groupby(g).agg(n=("valor_ano", "size"), r=("recencia_dias", "mean"), c=("compras_ano", "mean"), v=("valor_ano", "mean")).sort_values("v", ascending=False)
        w = [numeros(q)[1:5] for q in L.pg.eval_on_selector_all("#t2 tr", "r=>r.map(x=>x.innerText)")]; w = sorted(w, key=lambda z: -z[3][0]); ok = all(abs(a - e) <= .5 * 10 ** -c + 1e-6 for q, l in zip(w, t.values) for (a, c), e in zip(q, l)); res.append(ok); L.feitos += 1
        if not ok: print("   DIFERENTE H10 perfis", k, w, t.values)
def h11(L):
    p = pd.read_csv(D + "lojas_perfil.csv").set_index("loja"); Z = StandardScaler().fit_transform(p)
    for m in ("ward", "single", "complete", "average"): L.poe(lg=m); h = linkage(Z, m); L.poe(ct=60); c, _ = numeros(L.texto("oct"))[0]; gs = fcluster(h, c, "distance"); L.igual(f"corte {m}", "oct", len(set(gs)), 1)
    e = pd.read_csv(D + "entregas.csv")[["leste_km", "norte_km"]].values; op = L.pg.evaluate("()=>{const e=[...document.querySelectorAll('#cd input')][0];return[e.id,+e.min,+e.max,+e.step]}")
    for x, n in ((.3, 5), (.8, 8), (1.2, 5)):
        L.poe(**{op[0]: x if op[2] < 9 else x * 10, "m4": n}); r = numeros(L.texto("or4"))[0][0]; g = DBSCAN(eps=r, min_samples=n).fit_predict(e); L.igual(f"DBSCAN {r}/{n} grupos", "ng", g.max() + 1); L.igual("ruído", "nr", (g < 0).sum(), 0)
def h12(L):
    m = pd.read_csv(D + "municipios.csv").set_index("municipio")
    for f in ([], [0], [7]):
        c = [i for i in range(8) if i not in f]; L.marca("#cx input", c); q = PCA().fit(StandardScaler().fit_transform(m.iloc[:, c])); n = numeros(L.texto("t2")); k = len(c)
        L.igual(f"autovalores sem {f}", "t2", np.ravel(np.c_[q.explained_variance_, 100 * q.explained_variance_ratio_, 100 * q.explained_variance_ratio_.cumsum()]), [4 * i + j for i in range(k) for j in (1, 2, 3)])
    L.marca("#cx input", range(8)); q = PCA(1).fit(Z := StandardScaler().fit_transform(m)); s = np.sign(q.components_.sum()); N = s * q.transform(Z)[:, 0]
    for i in (60, 180, 117): L.poe(mu=i); L.igual(f"nota {m.index[i]}", "nt", N[i])
def h13(L):
    for x, n in ((40, 5), (40, 15), (30, 10), (14, 20)):
        v = np.array([10, 12, 11, 13, 12] * (n // 5) + [x], float); L.poe(x1=x, n1=n); a, b = np.percentile(v, [25, 75]); md = np.median(v); t = L.pg.eval_on_selector_all("#t1 tr", "r=>r.map(x=>x.cells[1].innerText)"); z = [numeros(k) for k in t]
        for w, e in ((z[0][-1], (x - v.mean()) / v.std(ddof=1)), (z[1][0], a - 1.5 * (b - a)), (z[1][1], b + 1.5 * (b - a)), (z[2][-1], .6745 * (x - md) / np.median(abs(v - md)))):
            ok = abs(w[0] - e) <= .5 * 10 ** -w[1] + 1e-6; res.append(ok); L.feitos = getattr(L, "feitos", 0) + 1
            if not ok: print("   DIFERENTE H13", x, n, w, e)
    d = pd.read_csv(D + "vendas_diarias.csv", parse_dates=["data"]).set_index("data").vendas_mil; g = d.groupby(d.index.dayofweek); r = .6745 * (d - g.transform("median")) / (d - g.transform("median")).abs().groupby(d.index.dayofweek).transform("median"); a, b = d.quantile([.25, .75])
    for lz, li, lc in ((3, 1.5, 5), (2, 1, 3.5), (1.5, .5, 2)): L.poe(lz=lz, li=li, lc=lc); L.igual(f"dias apontados {lz}/{li}/{lc}", "l2", [((d - d.mean()).abs() / d.std() > lz).sum(), ((d < a - li * (b - a)) | (d > b + li * (b - a))).sum(), (r.abs() > lc).sum()])
    t = pd.read_csv(D + "transacoes.csv"); x = ["valor", "hora", "distancia_km", "compras_no_dia"]
    for dia in (False, True):
        q = (t[t.hora >= 6] if dia else t).reset_index(drop=True); Z = StandardScaler().fit_transform(q[x]); f = q.fraude.values; L.poe(no=dia)
        N = {"if": -IsolationForest(n_estimators=300, random_state=42).fit(q[x]).score_samples(q[x]), "lof": -LocalOutlierFactor(n_neighbors=50).fit(Z).negative_outlier_factor_}
        for m, s in N.items():
            for n in (40, 200): L.poe(m4=m, na=n); c = f[np.argsort(-s, kind="stable")[:n]].sum(); L.igual(f"{m} {n} alertas", "f4", c, 0); L.igual("ganho", "gn", c * 260 - n * 15)
def h14(L):
    from mlxtend.frequent_patterns import apriori, association_rules
    c = pd.read_csv(D + "cestas.csv"); c = pd.crosstab(c.cesta, c.item).astype(bool)
    for s, k, l in ((.05, .4, 0), (.1, .4, 0), (.05, .5, 2), (.02, .3, 1.5)):
        L.poe(ms=s, mc=k, ml=l, qt=1, **{"or": "l"}); f = apriori(c, min_support=s - 1e-9, use_colnames=True); r = association_rules(f, metric="confidence", min_threshold=k - 1e-9); r = r[(r.antecedents.str.len() == 1) & (r.consequents.str.len() == 1) & (r.lift >= l - 1e-9)]
        L.igual(f"conjuntos {s}", "cf", len(f)); L.igual(f"regras {s}/{k}/{l}", "nr", len(r)); m = r.sort_values("lift", ascending=False).iloc[0]; L.igual("maior lift", "t3", [m.support, m.lift], [0, 2])
def h15(L):
    c, u = pd.read_csv(D + "cancelamento.csv"), pd.read_csv(D + "clube_em_uso.csv"); m = logit().fit(c[CL], c.cancelou); au = lambda k, d: roc_auc_score(d.cancelou, k.predict_proba(d[CL])[:, 1])
    def psi(v, d):
        q = np.unique(np.quantile(c[v], [.2, .4, .6, .8])); a, b = (np.bincount(np.searchsorted(q, k), minlength=len(q) + 1) / len(k) for k in (c[v], d[v])); a, b = a.clip(1e-4), b.clip(1e-4); return ((b - a) * np.log(b / a)).sum()
    for a, b in ((40, 30), (20, 30), (70, 20)): x, y = np.array([.5, .3, .2]), np.array([a, b, 100 - a - b]) / 100; L.poe(f1=a, f2=b); L.igual(f"PSI {a}/{b}", "psi1", ((y - x) * np.log(y / x)).sum())
    for me in (1, 7, 9, 12):
        d = u[u.mes == me]; L.poe(me=me); L.igual(f"mês {me} AUC", "au", au(m, d)); L.igual("cancelaram", "ca", 100 * d.cancelou.mean()); g = 100 * d.groupby("usa_app").cancelou.mean(); L.igual("por aplicativo", "ap", [g[1], g[0]], [1, 3])
        for v in CL: L.poe(va=v); L.igual(f"PSI {v}", "ps", psi(v, d))
    P = pd.DataFrame({k: {"a": au(m, d), "p": psi("dias_sem_comprar", d)} for k, d in u.groupby("mes")}).T
    for a, p, s in ((.72, .25, 1), (.78, .1, 1), (.78, .1, 2), (.65, .15, 3)):
        f = (P.a < a) | (P.p > p); g = f.rolling(s).sum() == s; L.poe(la=a, lp=p, sg=str(s)); L.igual(f"limites {a}/{p}/{s}", "pa", g.idxmax()); L.igual("falsos", "af", g[g.index < 7].sum()); L.igual("atraso", "at", g[g.index >= 7].idxmax() - 7)
    pv = u[u.mes >= 11]; L.igual("campeão", "cp", au(m, pv))
    for a, b in ((9, 10), (1, 10), (1, 6), (7, 8)): t = u[u.mes.between(a, b)]; k = logit().fit(t[CL], t.cancelou); L.poe(de=1); L.poe(ate=b); L.poe(de=a); L.igual(f"desafiante {a}-{b}", "dp", au(k, pv)); L.igual("no treino", "dt", au(k, t))
def h16(L):
    c = pd.read_csv(D + "credito_regioes.csv"); tr, te = train_test_split(c, test_size=.4, random_state=42, stratify=c.regiao); X = ["renda", "atraso_dias", "meses_emprego", "distancia_centro_km"]; b, bom = (te.regiao == "B").values, te.pagou_de_fato.values == 1
    L.poe(ta=60, tb=42); L.igual("razão", "ra", .7); L.poe(cv="3", co=40); L.igual("acerto pela distância", "ac", 100 * ((te[X[3]] > 9.2).values == b).mean()); L.poe(cv="0", co=30); L.igual("acerto pela renda", "ac", 100 * ((te.renda < 2700).values == b).mean())
    for q, l in ((range(4), .2), (range(3), .2), (range(3), .24), ([1], .15), ([0, 3], .3), ([1, 2], .2)):
        x = [X[i] for i in q]; ok = logit().fit(tr[x], tr.marcado_inadimplente).predict_proba(te[x])[:, 1] < l; L.marca("#cx input", range(4)); L.marca("#cx input", q); L.poe(li=l); t = [ok[~b].mean(), ok[b].mean()]
        L.igual(f"taxas {list(q)}/{l}", "t3", 100 * np.array(t + [1 - ok[bom & ~b].mean(), 1 - ok[bom & b].mean()])); L.igual("razão", "rz", min(t) / max(t)); L.igual("calote", "cl", 100 * (1 - bom[ok].mean())); L.igual("aprovados", "ap", 100 * ok.mean())
    m = logit().fit(tr[X[:3]], tr.marcado_inadimplente)
    for v in ((1900, 21, 8), (4000, 5, 40), (1200, 40, 3)): L.poe(e0=v[0], e1=v[1], e2=v[2]); d = pd.DataFrame([v], columns=X[:3]); L.igual(f"risco {v}", "ri", 100 * m.predict_proba(d)[0, 1]); g = L.pg.inner_html("#g5"); w = [numeros(k)[0] for k in re.findall(r">([+−-]?\d,\d\d)</text>", g)]; z = m[1].coef_[0] * m[0].transform(d)[0]; ok = len(w) == 3 and all(abs(a - e) < .006 for (a, _), e in zip(w, z)); res.append(ok); print("" if ok else f"   DIFERENTE H16 {w} {z}", end="")
    p = pd.read_csv(D + "pesquisa_sem_nome.csv"); p["f"] = pd.cut(p.idade, [17, 39, 59, 80]).astype(str); p["z"] = p.bairro.str[-2:].astype(int) % 5
    for lo, i, s in (("b", "e", True), ("b", "f", True), ("z", "f", True), ("z", "e", False), ("b", "n", False)):
        k = [{"b": "bairro", "z": "z"}[lo]] + {"e": ["idade"], "f": ["f"], "n": []}[i] + ["sexo"] * s; n = p.groupby(k).size(); L.poe(lo=lo, id=i, sx=s); L.igual(f"únicos {k}", "un", 100 * (n == 1).sum() / 1000); L.igual("menor", "mg", n.min()); L.igual("em grupos < 10", "pg", n[n < 10].sum())

if __name__ == "__main__":
    with sync_playwright() as p:
        nav = p.chromium.launch()
        for nome in [f"h{i:02d}" for i in range(1, 17)]:
            if so and nome.upper() not in so: continue
            L = Lab(nav, nome.upper()); antes = res.count(False); globals()[nome](L)
            if L.erros: print("   ERRO na página:", L.erros); res.append(False)
            print(f"{nome.upper()}: {getattr(L, 'feitos', 0)} valores conferidos, {res.count(False) - antes} diferentes", flush=True); L.pg.close()
    print(f"\nTotal: {len(res)} comparações, {res.count(False)} diferentes"); sys.exit(res.count(False) > 0)
