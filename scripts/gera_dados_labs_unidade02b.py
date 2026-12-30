"""Dados prontos dos laboratórios H06 a H08: probabilidades e notas dos mesmos modelos dos encontros 6, 7, 8 e 14.
Executar na raiz, depois de gera_bases_unidade02.py: python scripts/gera_dados_labs_unidade02b.py"""
import contextlib, io, json, os, sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
sys.path.insert(0, "scripts")
from executa_codigos import celulas
def grava(nome, d): json.dump(d, open(f"fontes_lab/dados/{nome}.json", "w"), separators=(",", ":"), ensure_ascii=False)
lista = lambda v, c=4: [round(float(k), c) for k in v]
inteiros = lambda v: [int(k) for k in v]
os.makedirs("fontes_lab/dados", exist_ok=True); CEL = celulas("02"); os.chdir("datasets"); E = {}
for n in ("e6", "e7", "e8"):
    d = {}
    with contextlib.redirect_stdout(io.StringIO()):
        for k, c in CEL.items():
            if k.startswith(n + "_") and k not in ("e7_g", "e8_c", "e8_e", "e8_f"): exec(c, d)
    E[n] = d
os.chdir("..")
e6, e7, e8 = E["e6"], E["e7"], E["e8"]

# H06: crediário (logística) e clube (oito modelos do encontro 7 e floresta ajustada do encontro 8)
m = e6["logit"]
risco = {n: e7["risco"](mo, e7["Xte"]) for n, mo in e7["modelos"].items()}
risco["SVM"] = 1 / (1 + np.exp(-risco["SVM"]))                   # só para caber entre 0 e 1: a ordem, e portanto a ROC, não muda
grava("limiar", {"cred": {"y": inteiros(e6["yte"]), "p": lista(e6["prob"], 5), "b0": round(float(m.intercept_[0]), 5), "b": lista(m.coef_[0], 5)},
                 "clube": {"y": inteiros(e7["yte"]), "dias": inteiros(e7["Xte"]["dias_sem_comprar"]), "modelos": {n: lista(p, 5) for n, p in risco.items()}},
                 "custo": {"ytr": inteiros(e8["ytr"]), "ptr": lista(e8["prob"], 5), "pte": lista(e8["ptest"], 5)}})

# H07: crediário em duas variáveis (KNN) e clube no treino e no teste (árvore)
g = lambda X, y, c: {**{k: lista(X[k], 1) for k in c}, "y": inteiros(y)}
c2 = ["atraso_dias", "renda_comprometida"]; xc = e6["xc"]
grava("vizinhos", {"treino": g(e6["Xtr"], e6["ytr"], c2), "teste": g(e6["Xte"], e6["yte"], c2)})
grava("arvore", {"treino": {**{k: inteiros(e6["Ctr"][k]) for k in xc}, "y": inteiros(e6["ctr"])}, "teste": {**{k: inteiros(e6["Cte"][k]) for k in xc}, "y": inteiros(e6["cte"])}})

# H08: polinômios, curvas de complexidade, validação cruzada e busca em grade
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold, cross_val_score, cross_val_predict
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
r = np.random.default_rng(11); xa = np.sort(r.uniform(24, 34, 14)); fun = lambda t: 60 + 45 / (1 + np.exp(-(t - 29) * 1.1)); ya = fun(xa) + r.normal(0, 5, 14); xv = r.uniform(24.3, 33.7, 14); yv = fun(xv) + r.normal(0, 5, 14)
u = lambda t: (t - 29) / 5; gx = np.linspace(24.05, 33.95, 100); eq = lambda a, b: round(float(np.sqrt(np.mean((a - b) ** 2))), 2)
def freado(grau, forca):                                         # Ridge no polinômio; força 0 é o ajuste comum. Colunas padronizadas pelo treino
    M = lambda t: np.vander(u(t), grau + 1)[:, :-1]
    if forca == 0: c = np.polyfit(u(xa), ya, grau); f = lambda t: np.polyval(c, u(t))
    else:
        from sklearn.linear_model import Ridge; from sklearn.pipeline import make_pipeline; from sklearn.preprocessing import StandardScaler
        m = make_pipeline(StandardScaler(), Ridge(forca)).fit(M(xa), ya); f = lambda t: m.predict(M(t))
    return {"tr": eq(ya, f(xa)), "te": eq(yv, f(xv)), "c": [round(float(k), 1) for k in np.clip(f(gx), -999, 999)]}
graus = [freado(d, 0) for d in range(1, 12)]; forcas = [0, .0001, .001, .01, .03, .1, .3, 1, 3, 10, 30, 100, 1000]; freios = [freado(11, a) for a in forcas]
Xtr, ytr = e7["Xtr"], e7["ytr"]; cv = StratifiedKFold(5, shuffle=True, random_state=42)
def curva(faz, valores):
    return [[v, round(roc_auc_score(ytr, faz(v).fit(Xtr, ytr).predict_proba(Xtr)[:, 1]), 5), round(roc_auc_score(ytr, cross_val_predict(faz(v), Xtr, ytr, cv=cv, method="predict_proba")[:, 1]), 5)] for v in valores]
arv = curva(lambda d: DecisionTreeClassifier(max_depth=d, random_state=42), range(1, 15))
knn = curva(lambda k: e7["esc"](KNeighborsClassifier(k)), [401, 301, 201, 151, 101, 75, 45, 31, 21, 15, 9, 5, 3, 1])
partes = {n: lista(cross_val_score(mo, Xtr, ytr, cv=cv, scoring="roc_auc"), 5) for n, mo in e7["modelos"].items()}
res = e8["gs"].cv_results_
grade = [[str(p["max_depth"]), p["min_samples_leaf"], p["max_features"], round(float(s), 4)] for p, s in zip(res["params"], res["mean_test_score"])]
grava("ajuste", {"xa": lista(xa, 5), "ya": lista(ya, 5), "xv": lista(xv, 5), "yv": lista(yv, 5), "gx": lista(gx, 2), "graus": graus, "forcas": forcas, "freios": freios, "arvore": arv, "knn": knn, "partes": partes, "grade": grade})
print("dados dos laboratórios H06 a H08 gravados")
if __name__ == "__main__":
    print("graus", [(g["tr"], g["te"]) for g in graus], "\nfreios", [(a, g["tr"], g["te"]) for a, g in zip(forcas, freios)])
    print("arvore", arv, "\nknn", knn); print({n: (np.mean(v).round(3), np.std(v).round(3)) for n, v in partes.items()}); print(sorted(grade, key=lambda t: -t[3])[:4], sorted(grade, key=lambda t: t[3])[:2])
