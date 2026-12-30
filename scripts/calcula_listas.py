"""Calcula todos os números das listas de exercícios. Uso na raiz: python scripts/calcula_listas.py (imprime os valores)
Os textos em fontes_listas/ citam estes valores por nome; scripts/monta_listas.py junta os dois."""
import re

import numpy as np
import pandas as pd
from catalogo import RAIZ

D = RAIZ / "datasets"


def le(nome, **k):
    return pd.read_csv(D / f"{nome}.csv", **k)


def unidade1():
    r = {}
    dem, prev = np.array([60, 75, 50, 80, 65]), np.array([58, 78, 55, 76, 66])

    def custo(c):
        return np.maximum(c - dem, 0) * 2 + np.maximum(dem - c, 0) * 5
    r["fixa"], r["prev"] = custo(65).sum(), custo(prev).sum()
    r["economia"] = r["fixa"] - r["prev"]
    r["fixa_dias"], r["prev_dias"] = [" + ".join(map(str, custo(c))) for c in (np.full(5, 65), prev)]
    c = le("clientes_rfv")
    r["media"], r["mediana"], r["maximo"] = c.valor_ano.mean(), c.valor_ano.median(), c.valor_ano.max()
    top = c.nlargest(30, "valor_ano")
    r["top_pct"] = 100 * top.valor_ano.sum() / c.valor_ano.sum()
    s = c[(c.recencia_dias > 180) & (c.compras_ano >= 6)]
    r["sumidos"], r["sumidos_valor"], r["mais180"] = len(s), s.valor_ano.sum(), (c.recencia_dias > 180).sum()
    b = le("lojas_bruta")
    r["linhas"], r["lojas"], r["vazios"] = len(b), b.loja.nunique(), b.fluxo_dia.isna().sum()
    r["alto"], r["segundo"] = b.faturamento_mil.nlargest(2)
    u = b.drop_duplicates()
    r["media_errada"] = u.faturamento_mil.mean()
    r["media_certa"] = u.faturamento_mil.where(u.faturamento_mil < 1000, u.faturamento_mil / 10).mean()
    r["media_dif"] = r["media_errada"] - r["media_certa"]
    return r


def unidade2():
    from sklearn.linear_model import LinearRegression, LogisticRegression
    from sklearn.metrics import confusion_matrix, roc_auc_score
    from sklearn.model_selection import StratifiedKFold, cross_val_predict, train_test_split
    from sklearn.tree import DecisionTreeClassifier
    from statsmodels.tsa.seasonal import seasonal_decompose
    r = {}
    t = pd.Series([300, 340, 360, 2000])                                  # fluxo no treino, com um valor estranho
    r["fluxo_media"], r["fluxo_mediana"] = t.mean(), t.median()
    x, y = np.array([1, 2, 3, 4]), np.array([10, 13, 15, 18])
    b1, b0 = np.polyfit(x, y, 1)
    r["b1"], r["b0"], r["prev5"], r["prev20"], r["residuo3"] = b1, b0, b0 + 5 * b1, b0 + 20 * b1, 15 - b0 - 3 * b1
    # o modelo B dos encontros 3 e 7
    b = le("lojas_bruta").drop_duplicates()
    b["shopping"] = (b.tipo_ponto.str.strip().str.lower() == "shopping").astype(int)
    b.loc[b.faturamento_mil > 1000, "faturamento_mil"] /= 10
    tr, te = train_test_split(b, test_size=.3, random_state=42)
    med, V = tr.fluxo_dia.median(), ["divulgacao_mil", "fluxo_dia", "area_m2", "shopping"]
    m = LinearRegression().fit(tr.fillna({"fluxo_dia": med})[V], tr.faturamento_mil)
    r["cb0"] = m.intercept_
    r.update(zip(("cdiv", "cflu", "carea", "cshop"), m.coef_))
    c = [round(r["cb0"], 1), *[round(v, 3) for v in m.coef_]]
    p = [c[0], c[1] * 8, c[2] * 500, c[3] * 150, c[4]]
    r["parcelas"] = " + ".join(f"{v:.1f}".replace(".", ",") for v in p)
    r["loja_nova"], r["mais_area"] = sum(p), 20 * c[3]
    # séries
    s = le("vendas_mensais", index_col="mes", parse_dates=True).asfreq("MS")
    ix = seasonal_decompose(s.vendas_mil, model="multiplicative").seasonal.iloc[:12]
    v = s.vendas_mil
    r["dez"], r["jul"], r["idez"], r["ijul"] = v["2026-12-01"], v["2026-07-01"], ix.iloc[11], ix.iloc[6]
    r["dez_aj"], r["jul_aj"] = r["dez"] / round(r["idez"], 2), r["jul"] / round(r["ijul"], 2)
    r["dif"], r["dif_aj"] = 100 * (r["dez"] / r["jul"] - 1), 100 * (r["dez_aj"] / r["jul_aj"] - 1)
    obs, prev = [100, 110, 90, 130], [100.0]
    for o in obs:
        prev.append(.4 * o + .6 * prev[-1])
    for i, q in enumerate(prev[1:], 2):
        r[f"s{i}"] = q
    e = np.array(obs[1:]) - np.array(prev[1:4])
    r["smae"], r["srmse"] = np.abs(e).mean(), (e ** 2).mean() ** .5
    r["serros"] = "; ".join(f"{abs(k):.1f}".replace(".", ",") for k in e)
    placar = (RAIZ / "unidades/unidade_02_modelagem_supervisionada/slides/dados/e5_g.txt").read_text(encoding="utf-8")
    for nome, chave in {"Ingenua sazonal": "bt_ing", "Holt-Winters": "bt_hw", "SARIMA + campanha": "bt_sar"}.items():
        r[chave] = float(re.search(re.escape(nome) + r".*MAE = ([\d.]+)", placar)[1])
    # logística à mão
    for d in (10, 40, 70):
        r[f"z{d}"] = -3 + .06 * d
        r[f"p{d}"] = 1 / (1 + np.exp(-r[f"z{d}"]))
    r["odds10"] = np.exp(.6)
    r["dias_meio"] = 3 / .06

    def gini(a, b):
        return 1 - (a / (a + b)) ** 2 - (b / (a + b)) ** 2
    r["g0"], r["ga"], r["gb"] = gini(30, 20), gini(27, 3), gini(3, 17)
    r["gdepois"] = (30 * r["ga"] + 20 * r["gb"]) / 50
    vp, fn, fp, vn = 30, 20, 45, 405
    r["acu"], r["pre"], r["rec"] = 100 * (vp + vn) / 500, 100 * vp / (vp + fp), 100 * vp / (vp + fn)
    r["f1"], r["preguica"] = 2 * vp / (2 * vp + fp + fn), 100 * (fp + vn) / 500
    # sobreajuste: árvore no clube, como no encontro 7
    k = le("cancelamento")
    X, y = k.drop(columns=["cliente", "cancelou"]), k.cancelou
    a, _, ya, _ = train_test_split(X, y, test_size=.3, random_state=42, stratify=y)
    cv = StratifiedKFold(5, shuffle=True, random_state=42)
    for d in (2, 4, 8, 12):
        arv = DecisionTreeClassifier(max_depth=d, random_state=42)
        r[f"tr{d}"] = roc_auc_score(ya, arv.fit(a, ya).predict_proba(a)[:, 1])
        r[f"va{d}"] = roc_auc_score(ya, cross_val_predict(arv, a, ya, cv=cv, method="predict_proba")[:, 1])
    # custo por limiar, no crediário
    k = le("crediario")
    X, y = k[["atraso_dias", "renda_comprometida", "meses_cadastro"]], k.inadimplente
    a, b, ya, yb = train_test_split(X, y, test_size=.3, random_state=42, stratify=y)
    p = LogisticRegression(C=1e6, max_iter=5000).fit(a, ya).predict_proba(b)[:, 1]
    for lim in (50, 30, 20):
        _, fp, fn, _ = confusion_matrix(yb, p >= lim / 100).ravel()
        r[f"fp{lim}"], r[f"fn{lim}"] = fp, fn
        r[f"acu{lim}"], r[f"c{lim}"], r[f"d{lim}"] = 100 * (300 - fp - fn) / 300, 400 * fn + 80 * fp, 150 * fn + 120 * fp
    r["c_dif"] = r["c50"] - r["c20"]
    r["c_todos"], r["d_todos"] = 400 * yb.sum(), 150 * yb.sum()
    return r


def unidade3():
    from sklearn.cluster import DBSCAN, KMeans
    from sklearn.decomposition import PCA
    from sklearn.metrics import silhouette_score
    from sklearn.preprocessing import StandardScaler
    r = {"man": 6 + 8, "euc": (6 ** 2 + 8 ** 2) ** .5, "che": 8}
    # escala: renda em reais e idade em anos; desvios dados no enunciado
    P = {"Ana": (3000, 25), "Beto": (3100, 60), "Caio": (3600, 27)}
    for q in ("Beto", "Caio"):
        dr, di = abs(P[q][0] - P["Ana"][0]), abs(P[q][1] - P["Ana"][1])
        r[f"b_{q}"], r[f"z_{q}"] = (dr ** 2 + di ** 2) ** .5, ((dr / 1000) ** 2 + (di / 12) ** 2) ** .5
    a, b, c = np.array([4, 2, 0]), np.array([8, 4, 0]), np.array([0, 2, 4])
    r["cos_ab"], r["cos_ac"] = [float(a @ q / np.linalg.norm(a) / np.linalg.norm(q)) for q in (b, c)]
    r["dist_ab"], r["dist_ac"] = np.linalg.norm(a - b), np.linalg.norm(a - c)
    r["jac"] = 2 / 5
    x = np.array([1, 3, 8, 10, 12.])
    k = KMeans(2, init=np.array([[1.], [3.]]), n_init=1).fit(x[:, None])
    r["km1"], r["km2"] = sorted(k.cluster_centers_.ravel())
    r["inercia"] = k.inertia_
    # inércia depois da primeira rodada: grupos {1} e {3, 8, 10, 12}
    r["inercia1"] = ((x[1:] - x[1:].mean()) ** 2).sum()
    r["centro1"] = x[1:].mean()
    lp = StandardScaler().fit_transform(le("lojas_perfil").set_index("loja"))
    for q in (2, 3, 4, 5):
        m = KMeans(q, n_init=10, random_state=42).fit(lp)
        r[f"li{q}"], r[f"ls{q}"], r[f"lt{q}"] = m.inertia_, silhouette_score(lp, m.labels_), ", ".join(map(str, sorted(np.bincount(m.labels_))))
    pts = np.array([0, .8, 1.6, 2.4, 5, 5.5, 9.])
    g = DBSCAN(eps=1, min_samples=3).fit(pts[:, None])
    r["dbs"] = " ".join(map(str, g.labels_))
    r["dbs_nucleo"] = " e ".join(f"{v:.1f}".replace(".", ",") for v in pts[g.core_sample_indices_])
    p = PCA().fit(lp)
    for i in range(3):
        r[f"pv{i + 1}"] = 100 * p.explained_variance_ratio_[i]
    r["pv12"] = 100 * p.explained_variance_ratio_[:2].sum()
    s = np.sign(p.components_[0][1])                                      # orienta: mais bebidas = mais
    for n, v in zip(("ali", "beb", "lim", "pra", "fds"), p.components_[0] * s):
        r[f"c_{n}"] = v
    v = pd.Series([5, 6, 5, 7, 6, 30])
    q1, q3 = v.quantile([.25, .75])
    mad = (v - v.median()).abs().median()
    r["am"], r["adp"], r["az"], r["aq1"], r["aq3"] = v.mean(), v.std(), (30 - v.mean()) / v.std(), q1, q3
    r["alim"], r["amad"], r["amed"], r["arob"] = q3 + 1.5 * (q3 - q1), mad, v.median(), .6745 * (30 - v.median()) / mad
    r["ppre"], r["prec"] = 100 * 15 / 50, 100 * 15 / 25
    r["pgan"], r["pgan2"] = 15 * 300 - 50 * 20, 20 * 300 - 200 * 20
    n, tap, que, amb = 400, 80, 100, 40
    r["sup"], r["conf"], r["lift"] = 100 * amb / n, 100 * amb / tap, (amb / tap) / (que / n)
    r["conf_l"], r["lift_l"] = 100 * 60 / tap, (60 / tap) / (320 / n)
    return r


def unidade4():
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import train_test_split
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    r = {"lim": 15 / (.25 * 200)}
    for c in (20, 35, 60):
        r[f"v{c}"] = c / 100 * .25 * 200 - 15
    r["v20m"] = -r.pop("v20")                                             # valores negativos: o texto escreve o sinal
    k = le("cancelamento")
    X, y = k.drop(columns=["cliente", "cancelou"]), k.cancelou
    a, b, ya, yb = train_test_split(X, y, test_size=.3, random_state=42, stratify=y)
    p = make_pipeline(StandardScaler(), LogisticRegression()).fit(a, ya).predict_proba(b)[:, 1]
    r["elim"] = 10 / (.2 * 300)
    for nome, q in {"todos": np.ones(len(b), bool), "regra": (b.dias_sem_comprar > 30).values, "modelo": p >= r["elim"]}.items():
        r[f"o_{nome}"], r[f"i_{nome}"] = q.sum(), yb[q].sum()
        r[f"r_{nome}"] = round(yb[q].sum() * .2 * 300 - q.sum() * 10)
    r["g_modelo"], r["k_modelo"], r["menos"] = round(r["i_modelo"] * 60), r["o_modelo"] * 10, r["o_regra"] - r["o_modelo"]
    assert r["i_modelo"] - r["i_regra"] == 1                              # o texto diz "um cliente a mais"
    r["r_metade"] = -round(r["i_modelo"] * .1 * 300 - r["o_modelo"] * 10)
    assert r["v20m"] > 0 and r["r_metade"] > 0
    d = le("previsto_realizado")
    e = (d.realizado_mil - d.previsto_mil)
    r["pr_mae"], r["pr_mape"] = e.abs().mean(), 100 * (e.abs() / d.realizado_mil).mean()
    i = e.abs().idxmax()
    r["pr_mes"], r["pr_erro"], r["pr_prev"], r["pr_real"] = d.mes[i][5:7], abs(e[i]), d.previsto_mil[i], d.realizado_mil[i]
    r["pr_tot"] = 100 * (1 - d.realizado_mil.sum() / d.previsto_mil.sum())
    s = le("estoque_lojas")
    s["dias"] = s.estoque / s.venda_prevista_dia
    s = s.sort_values("dias")
    r["est_tab"] = "\n".join(f"| {q.loja} | {q.estoque} | {q.venda_prevista_dia} |" for q in s.sort_values("loja").head(5).itertuples())
    cinco = s.sort_values("loja").head(5).sort_values("dias")
    r["est_res"] = "; ".join(f"{q.loja}, {q.dias:.1f}".replace(".", ",") for q in cinco.itertuples())
    r["est_pedir"] = " e ".join(cinco.loja[cinco.dias < 5])
    r["est_todas"], r["est_n"] = ", ".join(s.loja[s.dias < 5]), (s.dias < 5).sum()
    antes, agora = np.array([.6, .3, .1]), np.array([.45, .3, .25])
    q = (agora - antes) * np.log(agora / antes)
    r["psi"], r["psi1"], r["psi3"] = q.sum(), q[0], q[2]
    r["ta"], r["tb"], r["raz"] = 100 * 240 / 300, 100 * 90 / 200, (90 / 200) / (240 / 300)
    r["faltam"] = int(np.ceil(round(.8 * .8 * 200, 6))) - 90
    z = le("pesquisa_sem_nome")
    z["faixa"] = pd.cut(z.idade, [17, 29, 44, 59, 80])

    def unicos(c):
        return 100 * (z.groupby(c, observed=True)[c[0]].transform("size") == 1).mean()
    r["u_bi"], r["u_bsi"], r["u_bf"] = unicos(["bairro", "idade"]), unicos(["bairro", "sexo", "idade"]), unicos(["bairro", "faixa"])
    return r


UNIDADES = {1: unidade1, 2: unidade2, 3: unidade3, 4: unidade4}

if __name__ == "__main__":
    for n, f in UNIDADES.items():
        print(f"\n== Unidade {n}")
        for k, v in f().items():
            print(f"{k:14s} {v if isinstance(v, str) else round(float(v), 4)}")
