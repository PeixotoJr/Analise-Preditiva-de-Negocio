"""Encontro 1: números e gráficos dos slides. Executar na raiz do repositório."""
import numpy as np, pandas as pd
D = "unidades/unidade_01_crisp_dm/slides/dados/"
dem = np.array([90, 110, 100, 120, 80]); prev = np.array([95, 108, 102, 114, 85])
def custo(compra):
    sobra, falta = np.maximum(compra - dem, 0), np.maximum(dem - compra, 0)
    return sobra, falta, sobra * 4 + falta * 10
for nome, c in (("fixa", np.full(5, 100)), ("prevista", prev)):
    s, f, t = custo(c); print(nome, s, f, t, "sobra", s.sum(), "falta", f.sum(), "custo", t.sum())
base = pd.read_csv("datasets/clientes_rfv.csv")
print(base.head(3)); print(base.shape); print(base[["recencia_dias", "compras_ano", "valor_ano"]].describe().round(1).loc[["mean", "min", "50%", "max"]])
h, b = np.histogram(base.recencia_dias, bins=range(0, 301, 30)); print(h, (base.recencia_dias > 90).sum(), (base.recencia_dias > 90).mean())
open(D + "hist.dat", "w").write("x y\n" + "\n".join(f"{x} {y}" for x, y in zip(b, list(h) + [0])))
