"""Unidade IV: dados dos gráficos e números de apoio. Executar na raiz, depois de executa_codigos.py e14 e15 e16 e17."""
import warnings; warnings.filterwarnings("ignore")
import contextlib, io, os, shutil, sys
import numpy as np, pandas as pd
sys.path.insert(0, "scripts")
from executa_codigos import celulas
S = os.path.abspath("unidades/unidade_04_estrategia_implementacao/slides/dados") + "/"
def g(nome, **c): pd.DataFrame(c).round(4).to_csv(S + nome + ".dat", sep=" ", index=False)
CEL = celulas("04"); os.chdir("datasets"); E = {}
for n in ("e14", "e15", "e16", "e17"):
    d = {}
    with contextlib.redirect_stdout(io.StringIO()):
        for k, c in CEL.items():
            if k.startswith(n + "_"): exec(c, d)
    E[n] = d
shutil.move("grafico_sinais.pdf", S + "grafico_sinais.pdf"); os.remove("modelo_clube.joblib"); os.remove("lista_do_mes.xlsx"); os.chdir("..")

# Encontro 14
e = E["e14"]; y, p = e["y"], e["prob"]; L = np.arange(.02, .701, .01); R = [e["resultado"](y, p >= l) for l in L]; g("curva", l=L, r=np.array(R) / 1000)
b = int(np.argmax(R)); print("melhor limiar", L[b].round(2), R[b], "em 0,22", e["resultado"](y, p >= .222)); print("ofertas x resultado", {round(l, 2): (int((p >= l).sum()), int(y[p >= l].sum()), round(e["resultado"](y, p >= l))) for l in (.1, .15, .18, .2, .222, .25, .3, .4, .5)})
o = np.argsort(-p); ac = np.cumsum(y[o]) / y.sum(); ii = np.r_[0, np.arange(9, 900, 10)]; g("ganho", x=100 * (ii + 1) / 900, y=100 * ac[ii]); print("ganhos", {n: (int(y[o][:n].sum()), round(100 * ac[n - 1]), round(e["resultado"](y, np.isin(np.arange(900), o[:n])))) for n in (45, 60, 90, 100, 180, 270, 450)})
print("eficácia mínima com as 100 ofertas", 20 * 100 / (300 * y[p >= .222].sum()))
# Compra diária: demanda de 8 a 12 caixas com a mesma chance; falta custa 6, sobra custa 2
D_ = np.arange(8, 13); print("custo esperado", {q: float(np.mean(6 * np.clip(D_ - q, 0, None) + 2 * np.clip(q - D_, 0, None))) for q in range(8, 13)})

# Encontro 15
q = E["e15"]["painel"]; t = np.arange(1, 13); g("painel", t=t, p=q.previsto_mil, r=q.realizado_mil); print(q.round(1).to_string()); print("ano", q.previsto_mil.sum(), q.realizado_mil.sum())
print("sinais", E["e15"]["imp"].to_dict())
c = E["e15"]["estoque"].sort_values("dias"); print(c.round(1).to_string())

# Encontro 16
e = E["e16"]; A = [(e["roc_auc_score"](d.cancelou, e["modelo"].predict_proba(d[e["x"]])[:, 1]), e["psi"](e["clube"].dias_sem_comprar, d.dias_sem_comprar), d.cancelou.mean(), (e["modelo"].predict_proba(d[e["x"]])[:, 1] >= .222).sum()) for _, d in e["uso"].groupby("mes")]
g("uso", m=t, auc=[a[0] for a in A], psi=[a[1] for a in A]); print("taxa e avisos por mês", [(round(a[2], 3), int(a[3])) for a in A])
def liq(m, d): a = m.predict_proba(d[e["x"]])[:, 1] >= .222; return round(.3 * 300 * d.cancelou[a].sum() - 20 * a.sum()), int(a.sum())
print("resultado meses 11 e 12", {n: liq(m, e["depois"]) for n, m in (("em uso", e["modelo"]), ("desafiante", e["desafiante"]))}, "meses 1 e 2", liq(e["modelo"], e["uso"][e["uso"].mes <= 2]))
antes, agora = np.array([.5, .3, .2]), np.array([.4, .3, .3]); print("PSI à mão", ((agora - antes) * np.log(agora / antes)).round(3), ((agora - antes) * np.log(agora / antes)).sum().round(3))

# Encontro 17
e = E["e17"]; cr = e["cred"]; print(cr.groupby("regiao").mean().round(2).to_string(), "\n", cr.corr(numeric_only=True).round(2).distancia_centro_km.to_dict()); print("correlação região-distância", np.corrcoef(cr.regiao == "B", cr.distancia_centro_km)[0, 1].round(2))
for nome, k in (("A", "A"), ("B", "B")): z = cr[cr.regiao == k].distancia_centro_km; h, bb = np.histogram(z, np.arange(0, 24, 1.5)); g("dist" + nome, x=bb[:-1] + .75, y=h)
