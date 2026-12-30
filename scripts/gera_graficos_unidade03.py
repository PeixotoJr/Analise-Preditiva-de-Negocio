"""Unidade III: dados dos gráficos (pgfplots/TikZ) e números de apoio. Executar na raiz, depois de executa_codigos.py.
Os gráficos do K-Means (encontro 9) vêm de gera_aula18.py."""
import warnings; warnings.filterwarnings("ignore")
import contextlib, io, os, sys
import numpy as np, pandas as pd
sys.path.insert(0, "scripts")
from executa_codigos import celulas
S = os.path.abspath("unidades/unidade_03_aprendizado_nao_supervisionado/slides/dados") + "/"
def g(nome, **c): pd.DataFrame(c).round(4).to_csv(S + nome + ".dat", sep=" ", index=False)
CEL = celulas("03"); os.chdir("datasets"); E = {}
for n in ("e10", "e11", "e12", "e13"):
    d = {}
    with contextlib.redirect_stdout(io.StringIO()):
        for k, c in CEL.items():
            if k.startswith(n + "_"): exec(c, d)
    E[n] = d
os.chdir("..")
from sklearn.cluster import KMeans; from sklearn.metrics import silhouette_score; from sklearn.neighbors import NearestNeighbors
from scipy.cluster.hierarchy import dendrogram, linkage, fcluster

# Encontro 10
e = E["e10"]; Z = e["Z"]; ks = range(2, 9); g("sil", k=list(ks), s=[silhouette_score(Z, e["agrupar"](k).labels_) for k in ks])
r = np.random.default_rng(2); U = r.uniform(0, 1, (300, 2)); g("cotu", k=range(1, 9), j=[KMeans(k, n_init=10, random_state=1).fit(U).inertia_ for k in range(1, 9)]); g("unif", x=U[:, 0], y=U[:, 1])
print("silhueta sem estrutura", [round(silhouette_score(U, KMeans(k, n_init=10, random_state=1).fit_predict(U)), 2) for k in range(2, 7)])
b = e["base"]; med = b.groupby("grupo").valor_ano.mean(); rec = b.groupby("grupo").recencia_dias.mean(); A = med.idxmax(); D = med.idxmin(); resto = [x for x in med.index if x not in (A, D)]; B, C = sorted(resto, key=lambda x: rec[x]); pos = 1
for nome, k in zip("ABCD", (A, B, C, D)):
    v = b[b.grupo == k].silhueta.sort_values().values; g("perf" + nome, x=v, y=np.arange(pos, pos + len(v))); pos += len(v) + 12
for k in (3, 5): q = b.assign(g=e["agrupar"](k).labels_).groupby("g")[e["colunas"]].agg("mean").round(1).assign(n=np.bincount(e["agrupar"](k).labels_)); print("K", k, "\n", q)
print(pd.crosstab(b.grupo, e["agrupar"](5).labels_)); print(pd.crosstab(b.grupo, e["agrupar"](3).labels_))
def dend(nome, link, rot, cortes=None):
    d = dendrogram(link, no_plot=True, labels=rot)
    with open(S + nome + ".tex", "w") as f:
        for x, y in zip(d["icoord"], d["dcoord"]): f.write("\\draw[anil,thick] " + "--".join(f"(axis cs:{(a + 5) / 10:.2f},{c:.3f})" for a, c in zip(x, y)) + ";\n")
    return d["ivl"]
ordem = dend("dendlojas", e["arvore"], list(e["lojas"].index)); print("ordem", ordem, "grupos", e["lojas"].grupo[ordem].tolist())

# Encontro 11
e = E["e11"]; xy = e["xy"].values; lab = e["modelo"].labels_; km = KMeans(3, n_init=10, random_state=42).fit_predict(xy); g("ent", x=xy[:, 0], y=xy[:, 1])
for k in range(-1, lab.max() + 1): g(f"db{'r' if k < 0 else k}", x=xy[lab == k, 0], y=xy[lab == k, 1])
for k in range(3): g(f"km{k}", x=xy[km == k, 0], y=xy[km == k, 1])
print("DBSCAN x KMeans\n", pd.crosstab(lab, km)); kd = np.sort(NearestNeighbors(n_neighbors=5).fit(xy).kneighbors(xy)[0][:, 4]); g("kdist", i=np.arange(1, len(kd) + 1), d=kd); print("kdist", kd[[200, 300, 350, 370, 380, 385, 390, 399]].round(2), "nucleos", len(e["modelo"].core_sample_indices_))
mun = e["mun"]; print(mun.describe().round(1).to_string()); print(mun.corr().round(2).to_string()); print("sem escala", dict(zip(mun.columns, e["sem_escala"].components_[0].round(2))), "variancias", mun.var().round(1).to_dict())
g("vexp", k=range(1, 9), v=100 * e["pca"].explained_variance_ratio_, a=100 * e["pca"].explained_variance_ratio_.cumsum(), l=e["pca"].explained_variance_); print("autovalores", e["pca"].explained_variance_.round(2))
zz = e["Z"]; ren, est = zz[:, 0], zz[:, 1]; rr = np.corrcoef(ren, est)[0, 1]; print("r renda-estudo", rr.round(3)); g("renest", x=ren, y=est); an = np.arange(0, 181, 5); g("giro", a=an, v=[np.var(ren * np.cos(np.radians(a)) + est * np.sin(np.radians(a))) for a in an])

# Encontro 12
e = E["e12"]; no = e["notas"]; g("mun2d", x=no.PC1, y=no.PC2); print("var2", no.var().round(2).to_dict()); top = ["M061", "M181"]; print(e["mun"].loc[["M061", "M092", "M048", "M181", "M137", "M098"]].to_string()); print(no.loc[["M061", "M092", "M181"]].round(2)); print(no.nlargest(2, "PC2").round(1), no.nsmallest(2, "PC2").round(1), no.nlargest(2, "PC3").round(1))
print("z M061", dict(zip(e["mun"].columns, e["Z"][list(e["mun"].index).index("M061")].round(2))))
P = e["p2"].transform(e["Zr"]); gr = e["grupo"]; rf = e["rfv"]; med = rf.groupby(gr).valor_ano.mean(); rec = rf.groupby(gr).recencia_dias.mean(); A, D = med.idxmax(), med.idxmin(); B, C = sorted([k for k in range(4) if k not in (A, D)], key=lambda k: rec[k])
for nome, k in zip("ABCD", (A, B, C, D)): g("pc" + nome, x=P[gr == k, 0], y=P[gr == k, 1]); g("t3" + nome, x=e["Zr"][gr == k, 0], y=e["Zr"][gr == k, 1], z=e["Zr"][gr == k, 2]); print(nome, P[gr == k].mean(0).round(2))
from sklearn.decomposition import PCA; Z8 = e["Z"]; print("silhueta k=3: 8 var", [round(silhouette_score(Z8, KMeans(k, n_init=10, random_state=42).fit_predict(Z8)), 2) for k in (2, 3, 4)]); print("RFV exp", e["p2"].explained_variance_ratio_.round(3))
g8 = KMeans(4, n_init=10, random_state=42).fit_predict(P); from sklearn.metrics import adjusted_rand_score as ari; print("RFV: grupos com 2 componentes x 3 variáveis, ARI", ari(gr, g8))
v = e["v"]; g("dia", t=np.arange(1, 365), y=v.values); f = v[e["z_rob"].abs() > 5]; g("diaf", t=[(d - v.index[0]).days + 1 for d in f.index], y=f.values); print("media", round(v.mean(), 1), "dp", round(v.std(), 1), "quartis", v.quantile([.25, .5, .75]).round(1).tolist(), "limites", e["q1"] - 1.5 * (e["q3"] - e["q1"]), e["q3"] + 1.5 * (e["q3"] - e["q1"])); print("z", e["z"][f.index].round(2).tolist(), "zrob", e["z_rob"][f.index].round(1).tolist())
vc = v.copy(); vc["2026-08-04"] = 20.5; zc = (vc - vc.mean()) / vc.std(); print("corrigido dp", round(vc.std(), 1), "z", zc[f.index].round(2).tolist(), "fora", (zc.abs() > 3).sum()); print("medianas", v.groupby(v.index.dayofweek).median().tolist(), "p5-95 terças", v[v.index.dayofweek == 1].drop(f.index, errors="ignore").agg(["min", "max"]).tolist()); g("semd", d=v.index.dayofweek + 1 + np.random.default_rng(1).uniform(-.22, .22, 364), y=v.values)
g("semdf", d=f.index.dayofweek + 1, y=f.values)

# Encontro 13
e = E["e13"]; t = e["t"]; am = t[t.fraude == 0].sample(700, random_state=1); g("tn", x=am.hora, y=am.valor); fr = t[t.fraude == 1]; g("tf", x=fr.hora, y=fr.valor); al = t.nlargest(40, "suspeita"); g("ta", x=al.hora, y=al.valor)
print("fraudes entre os 40, valor dos alertas", al.valor.sum(), "fraude valor", fr.valor.sum(), "mediana legit", t[t.fraude == 0].valor.median(), "P(>500)", (t.valor > 500).mean(), "hora<6", (t.hora < 6).mean(), len(t))
q = np.random.default_rng(3).normal(0, .55, (60, 2)); g("iso", x=q[:, 0] + 3, y=q[:, 1] + 3)
c = e["cestas"]; print("suporte\n", c.mean().sort_values(ascending=False)); print("pares", {(a, b): int((c[a] & c[b]).sum()) for a, b in [("carvão", "carne"), ("carvão", "cerveja"), ("pão", "café"), ("fralda", "lenço umedecido"), ("pão", "leite")]}); fq = e["frequentes"]; print(fq.itemsets.str.len().value_counts().to_dict())

# Mapas de calor (encontros 9 e 11), prontos para o TikZ
def calor(nome, M, lin, casas, teto, inverte=False):
    M = np.asarray(M, float); L = []
    for i, a in enumerate(lin):
        L.append(f"\\node[font=\\tiny,anchor=east] at (0,{-i - .5}) {{{a}}};")
        for j in range(len(lin)):
            tom = min(abs(M[i, j]) / teto, 1); tom = 1 - tom if inverte else tom
            L.append(f"\\fill[anil!{int(5 + 55 * tom)}] ({j},{-i}) rectangle ++(.96,-.96); \\node[font=\\tiny] at ({j + .48},{-i - .48}) {{{f'{M[i, j]:.{casas}f}'.replace('.', '{,}').replace('-', '$-$')}}};")
    open(S + nome + ".tex", "w").write("\n".join(L) + "\n")
from sklearn.metrics.pairwise import cosine_similarity, euclidean_distances
os.chdir("datasets"); d9 = {}
with contextlib.redirect_stdout(io.StringIO()): exec(CEL["e9_a"] + CEL["e9_b"], d9)
os.chdir(".."); ci = d9["cidades"]; calor("cal_euc", euclidean_distances(ci), ci.index, 0, 170, True); calor("cal_cos", cosine_similarity(ci), ci.index, 2, 1)
calor("cal_cor", mun.corr(), ["Renda", "Estudo", "Internet", "Saneamento", "População", "Empresas", "Frota", "Leitos"], 2, 1)
# Pontos de apoio (encontro 11): dois na orla e um em cada bairro
from itertools import combinations
o = xy[lab == 0]; DO = np.linalg.norm(o[:, None] - o[None], axis=2); par = list(min(combinations(range(len(o)), 2), key=lambda c: DO[:, list(c)].min(1).mean()))
def central(k): p = xy[lab == k]; return p[np.linalg.norm(p[:, None] - p[None], axis=2).mean(0).argmin()]
AP = np.array([o[par[0]], o[par[1]], central(1), central(2)]); g("apoio", x=AP[:, 0], y=AP[:, 1])
print("entregas: média até o CD", np.linalg.norm(xy, axis=1).mean().round(1), "até 4 pontos", np.linalg.norm(xy[:, None] - AP[None], axis=2).min(1).mean().round(1), AP.tolist(), "média da orla", o.mean(0).round(1), "orla: 1 ponto", DO.mean(0).min().round(1), "2 pontos", DO[:, par].min(1).mean().round(1))
