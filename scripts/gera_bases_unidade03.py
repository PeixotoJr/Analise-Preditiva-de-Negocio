"""Unidade III: cria as bases sintéticas dos encontros 10 a 13. Executar na raiz: python scripts/gera_bases_unidade03.py
A base clientes_rfv.csv (encontros 8 a 12) já existe em datasets/."""
import numpy as np, pandas as pd
D = "datasets/"

# 1. Perfil de vendas de 24 lojas: percentual das vendas por categoria e no fim de semana
r = np.random.default_rng(4); L = []
for n, m in [(9, (48, 14, 26, 4, 28)), (8, (30, 36, 8, 18, 52)), (7, (38, 28, 14, 2, 14))]:      # bairro, praia, centro
    L.append(np.array(m) + r.normal(0, 1, (n, 5)) * [4, 3.5, 3, 1.8, 4])
P = pd.DataFrame(np.vstack(L), columns=["alimentos", "bebidas", "limpeza", "praia", "fim_de_semana"]).clip(.5).round(1)
P = P.sample(frac=1, random_state=4).reset_index(drop=True); P.insert(0, "loja", [f"P{i:02d}" for i in range(1, 25)])
P.to_csv(D + "lojas_perfil.csv", index=False)

# 2. Pontos de entrega (km a partir do centro de distribuição): orla em curva, dois bairros densos e entregas isoladas
r = np.random.default_rng(8); t = r.uniform(0.15, 2.6, 170)
orla = np.c_[9 * np.cos(t), 9 * np.sin(t)] + r.normal(0, .3, (170, 2)); b1 = r.normal([0.3, 3.6], [.75, .6], (110, 2)); b2 = r.normal([4.2, 0.6], [.45, .8], (90, 2))
sol = np.c_[r.uniform(-10, 11, 30), r.uniform(-3, 11, 30)]
E = pd.DataFrame(np.vstack([orla, b1, b2, sol]).round(2), columns=["leste_km", "norte_km"]).sample(frac=1, random_state=8).reset_index(drop=True)
E.insert(0, "entrega", [f"E{i:03d}" for i in range(1, len(E) + 1)]); E.to_csv(D + "entregas.csv", index=False)

# 3. Indicadores de 184 municípios FICTÍCIOS: três forças ocultas (desenvolvimento, porte e turismo)
r = np.random.default_rng(16); n = 184; d, p, tu = r.normal(size=(3, n)); e = lambda s: r.normal(0, s, n)
M = pd.DataFrame({"renda_media": 1500 + 420 * (d + e(.35)), "anos_estudo": 8 + 1.2 * (d + e(.45)), "internet_pct": 62 + 11 * (d + e(.45)),
    "saneamento_pct": 48 + 14 * (d + e(.65)), "populacao_mil": np.exp(3.3 + .75 * (p + e(.2))), "empresas": np.exp(6.1 + .8 * (p + .25 * d + e(.25))),
    "frota_mil": np.exp(2.2 + .75 * (p + .2 * d + e(.3))), "leitos_turismo": np.exp(4.4 + .9 * (tu + e(.2)))})
M["internet_pct"] = M.internet_pct.clip(15, 98); M["saneamento_pct"] = M.saneamento_pct.clip(5, 98); M["renda_media"] = M.renda_media.clip(500)
for c, k in {"renda_media": 0, "anos_estudo": 1, "internet_pct": 1, "saneamento_pct": 1, "populacao_mil": 1, "empresas": 0, "frota_mil": 1, "leitos_turismo": 0}.items(): M[c] = M[c].round(k)
M.insert(0, "municipio", [f"M{i:03d}" for i in range(1, n + 1)]); M.to_csv(D + "municipios.csv", index=False)

# 4. Vendas diárias de uma loja: 52 semanas, com seis dias fora do padrão
r = np.random.default_rng(10); dias = pd.date_range("2026-01-05", periods=364, freq="D"); sem = np.array([20, 19, 21, 23, 30, 42, 34.])
v = sem[dias.dayofweek] * (1 + r.normal(0, .07, 364))
ev = {"2026-03-17": 41.0, "2026-05-09": 0.0, "2026-06-20": 18.5, "2026-08-04": 205.0, "2026-10-14": 38.0, "2026-11-28": 71.0}
for k, x in ev.items(): v[dias == k] = x
pd.DataFrame({"data": dias.strftime("%Y-%m-%d"), "vendas_mil": v.round(1)}).to_csv(D + "vendas_diarias.csv", index=False)

# 5. Compras no cartão da loja: 10.000 em um dia, 60 fraudes confirmadas depois
r = np.random.default_rng(29); N, F = 9940, 60; tarde = r.random(N) < .8
hora = np.where(tarde, r.normal(15, 3, N), r.normal(20.5, 1.2, N)).clip(7, 23.9); val = np.exp(r.normal(4.5, .65, N)) * (1 + .5 * (hora > 18)); dist = r.gamma(1.6, 3, N); nc = 1 + r.poisson(.5, N)
fh = np.where(r.random(F) < .55, r.uniform(0, 6, F), r.uniform(8, 23, F)); fv = np.exp(r.normal(5.5, .7, F)); fd = r.gamma(2.4, 6, F); fn = 1 + r.poisson(1.8, F)
T = pd.DataFrame({"valor": np.r_[val, fv].round(2), "hora": np.r_[hora, fh].round(1), "distancia_km": np.r_[dist, fd].round(1), "compras_no_dia": np.r_[nc, fn], "fraude": np.r_[np.zeros(N, int), np.ones(F, int)]})
T = T.sample(frac=1, random_state=29).reset_index(drop=True); T.insert(0, "compra", [f"T{i:05d}" for i in range(1, N + F + 1)]); T.to_csv(D + "transacoes.csv", index=False)

# 6. Cestas de supermercado: 1.000 cestas, uma linha por item
r = np.random.default_rng(6); C = []
for i in range(1, 1001):
    c = set(); s = lambda q: r.random() < q
    if s(.72): c.add("leite")
    if s(.40): c.add("pão")
    if s(.45 if "pão" in c else .20): c.add("café")
    if s(.42 if "café" in c else .12): c.add("açúcar")
    ch = s(.14)
    if ch: c.add("carvão")
    if s(.72 if ch else .10): c.add("carne")
    if s(.62 if ch else .16): c.add("cerveja")
    if s(.22): c.add("arroz")
    if s(.68 if "arroz" in c else .07): c.add("feijão")
    if s(.10): c.add("fralda")
    if s(.55 if "fralda" in c else .05): c.add("lenço umedecido")
    if not c: c.add("leite")
    C += [(i, x) for x in sorted(c)]
pd.DataFrame(C, columns=["cesta", "item"]).to_csv(D + "cestas.csv", index=False)
print("bases da Unidade III criadas")
