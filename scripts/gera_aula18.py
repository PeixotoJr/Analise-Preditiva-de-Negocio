"""Aula 18 (K-Means): gera a base sintética, os gráficos e todos os números dos slides.
Executar a partir da raiz do repositório: python scripts/gera_aula18.py"""
import numpy as np, pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler
SAIDA = "unidades/unidade_03_aprendizado_nao_supervisionado/slides/dados/"
M = {}                                             # macros LaTeX
br = lambda x, c=2: f"{x:,.{c}f}".replace(",", "X").replace(".", "{,}").replace("X", ".")

# 1. Base sintética da Rede Aroeira (recência, frequência e valor)
rng = np.random.default_rng(18)
perfis = [(45, 15, 8, 24, 4, 5200, 700), (90, 25, 10, 12, 3, 1800, 350),
          (75, 190, 35, 10, 2.5, 1900, 400), (90, 110, 35, 2.5, 1, 350, 120)]
partes = [np.c_[rng.normal(r, sr, n), rng.normal(f, sf, n), rng.normal(v, sv, n)]
          for n, r, sr, f, sf, v, sv in perfis]
base = pd.DataFrame(np.vstack(partes), columns=["recencia_dias", "compras_ano", "valor_ano"])
base["recencia_dias"] = base.recencia_dias.clip(1, 365).round().astype(int)
base["compras_ano"] = base.compras_ano.clip(1).round().astype(int)
base["valor_ano"] = base.valor_ano.clip(50).round(2)
base = base.sample(frac=1, random_state=18).reset_index(drop=True)
base.insert(0, "cliente", [f"C{i:03d}" for i in range(1, len(base) + 1)])
base.to_csv("datasets/clientes_rfv.csv", index=False)
X = base[["recencia_dias", "compras_ano", "valor_ano"]]

# 2. Modelo com dados padronizados
Z = StandardScaler().fit_transform(X)
km = KMeans(n_clusters=4, n_init=10, random_state=42).fit(Z)
med = X.groupby(km.labels_).mean()
ordem = [med.valor_ano.idxmax()]                                   # A: maior valor
resto = med.drop(ordem)
ordem += [resto[resto.valor_ano > 1000].recencia_dias.idxmin(), resto[resto.valor_ano > 1000].recencia_dias.idxmax(), resto.valor_ano.idxmin()]
seg = pd.Series(km.labels_).map({k: "ABCD"[i] for i, k in enumerate(ordem)})
tot = X.valor_ano.sum()
for s in "ABCD":
    g = X[seg == s]; m = g.mean()
    M[f"n{s}"] = str(len(g)); M[f"r{s}"] = br(m.recencia_dias, 0); M[f"f{s}"] = br(m.compras_ano, 1)
    M[f"v{s}"] = br(m.valor_ano, 0); M[f"p{s}"] = br(100 * g.valor_ano.sum() / tot, 0)
    g[["recencia_dias", "valor_ano"]].assign(valor_ano=g.valor_ano / 1000).to_csv(SAIDA + f"seg{s}.dat", sep=" ", index=False, header=["x", "y"])
X.assign(valor_ano=X.valor_ano / 1000)[["recencia_dias", "valor_ano"]].to_csv(SAIDA + "todos.dat", sep=" ", index=False, header=["x", "y"])

# 3. Efeito da escala
var = X.var(); M["pesoValor"] = br(100 * var.valor_ano / var.sum(), 1)
cru = KMeans(n_clusters=4, n_init=10, random_state=42).fit(X).labels_
tab = pd.crosstab(seg, cru); print(tab)
mist = [k for k in tab if tab.loc["B", k] > 5 and tab.loc["C", k] > 5]      # grupos que misturam fiéis e em risco
for nome, k in zip(("Um", "Dois"), mist):
    M["mB" + nome] = str(tab.loc["B", k]); M["mC" + nome] = str(tab.loc["C", k])
for i, k in enumerate(mist + [k for k in tab if k not in mist]):
    pd.DataFrame({"x": X.recencia_dias[cru == k], "y": X.valor_ano[cru == k] / 1000}).to_csv(SAIDA + f"cru{i}.dat", sep=" ", index=False)

# 4. Escolha de K (prévia da aula 19)
nomes = dict(zip(range(2, 7), ["dois", "tres", "quatro", "cinco", "seis"]))
for k in range(2, 7):
    m = KMeans(n_clusters=k, n_init=10, random_state=42).fit(Z)
    M["j" + nomes[k]] = br(m.inertia_, 0); M["s" + nomes[k]] = br(silhouette_score(Z, m.labels_), 2)

# 5. Exemplo resolvido à mão: 6 clientes
P = np.array([[1, 1], [2, 1], [1, 2], [5, 4], [6, 5], [5, 6]], float); C = P[:2].copy()
for it in (1, 2, 3):
    d = np.linalg.norm(P[:, None] - C[None], axis=2); g = d.argmin(1); J1 = (d.min(1) ** 2).sum()
    novo = np.array([P[g == k].mean(0) for k in (0, 1)]); J2 = sum(((P[g == k] - novo[k]) ** 2).sum() for k in (0, 1))
    print("it", it, "\n", d.round(2), g, novo.round(3).tolist(), round(J1, 3), round(J2, 3)); C = novo

# 6. Limitação: duas meias-luas
from sklearn.datasets import make_moons
L, _ = make_moons(160, noise=0.06, random_state=18); g = KMeans(2, n_init=10, random_state=42).fit_predict(L)
for k in (0, 1): np.savetxt(SAIDA + f"lua{k}.dat", L[g == k], fmt="%.3f", header="x y", comments="")

# 7. Saídas do código e valores padronizados (slides de Python e de escala)
col = list(X.columns); r1 = base[col].describe().loc[["mean", "std", "min", "max"]].round(1)
perfil = base.assign(grupo=km.labels_).groupby("grupo")[col].mean().round(1)
open(SAIDA + "saida_resumo.txt", "w").write(r1.to_string() + "\n")
open(SAIDA + "saida_perfil.txt", "w").write(perfil.to_string() + "\n")
for j, c in enumerate(["R", "F", "V"]):
    M["med" + c] = br(X.iloc[:, j].mean(), 1); M["dp" + c] = br(X.iloc[:, j].std(ddof=0), 1)
    M["zUm" + c] = br(Z[0, j], 2).replace("-", "$-$"); M["zDois" + c] = br(Z[1, j], 2).replace("-", "$-$")
bruto = np.abs(X.iloc[0] - X.iloc[1]).values; pad = np.abs(Z[0] - Z[1])
for j, c in enumerate(["R", "F", "V"]):
    M["cb" + c] = br(100 * bruto[j] ** 2 / (bruto ** 2).sum(), 1); M["cz" + c] = br(100 * pad[j] ** 2 / (pad ** 2).sum(), 0)
with open(SAIDA + "cotovelo.dat", "w") as f:
    f.write("k j\n"); f.writelines(f"{k} {KMeans(k, n_init=10, random_state=42).fit(Z).inertia_:.1f}\n" for k in range(1, 9))
# Ótimo local: retângulo com início ruim e bom
Q = np.array([[0, 0], [0, 1], [4, 0], [4, 1]], float)
for ini in (Q[[0, 1]], Q[[0, 2]]):
    m = KMeans(2, init=ini, n_init=1).fit(Q); print("retângulo", m.cluster_centers_.tolist(), m.inertia_)
with open(SAIDA + "valores.tex", "w") as f:
    f.write("% Gerado por scripts/gera_aula18.py. Não editar à mão.\n")
    f.writelines(f"\\newcommand{{\\{k}}}{{{v}}}\n" for k, v in M.items())
print(M)
