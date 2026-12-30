"""Unidade II: cria as quatro bases sintéticas da Rede Aroeira. Executar na raiz: python scripts/gera_bases_unidade02.py"""
import numpy as np, pandas as pd
D = "datasets/"
sig = lambda z: 1 / (1 + np.exp(-z))

# 1. Lojas (regressão): uma linha por loja, em um mês típico
r = np.random.default_rng(5); n = 120
area = r.uniform(60, 400, n); fluxo = 150 + 1.1 * area + r.normal(0, 120, n); fluxo = fluxo.clip(100)
div = (1 + 0.016 * fluxo + r.normal(0, 2.2, n)).clip(0.5); shop = (r.random(n) < .35).astype(int)
vagas = (area / 12 + r.normal(0, 1.6, n)).round().clip(0)
fat = 40 + .25 * area + .12 * fluxo + 3.5 * div + 45 * shop + r.normal(0, 20, n)
lojas = pd.DataFrame({"loja": [f"L{i:03d}" for i in range(1, n + 1)], "area_m2": area.round(), "vagas": vagas, "fluxo_dia": fluxo.round(),
    "divulgacao_mil": div.round(1), "tipo_ponto": np.where(shop == 1, "shopping", "rua"), "idade_gerente": r.integers(24, 60, n),
    "dist_praia_km": r.uniform(.5, 15, n).round(1), "faturamento_mil": fat.round(1)})
lojas.to_csv(D + "lojas.csv", index=False)
b = lojas.copy()                                        # versão com problemas, para a aula de preparação
b.loc[r.choice(n, 9, replace=False), "fluxo_dia"] = np.nan
b.loc[[14, 77], "tipo_ponto"] = ["Shopping ", "RUA"]; b.loc[33, "faturamento_mil"] *= 10
pd.concat([b, b.iloc[[10, 50, 90]]]).to_csv(D + "lojas_bruta.csv", index=False)

# 2. Vendas mensais (séries): 72 meses, sazonalidade multiplicativa e campanhas em meses variados
r = np.random.default_rng(12); m = 72; t = np.arange(m)
saz = np.array([.93, .88, .95, .94, 1.0, .98, 1.08, .96, .93, .98, 1.05, 1.32]); promo = np.zeros(m, int)
for a in range(6): promo[a * 12 + r.choice(np.arange(1, 11), 3, replace=False)] = 1
rui = np.zeros(m)
for i in range(1, m): rui[i] = .5 * rui[i - 1] + r.normal(0, .022)
v = (400 + 5 * t) * saz[t % 12] * (1 + .08 * promo) * (1 + rui)
pd.DataFrame({"mes": pd.date_range("2021-01-01", periods=m, freq="MS").strftime("%Y-%m-%d"), "vendas_mil": v.round(1), "campanha": promo}).to_csv(D + "vendas_mensais.csv", index=False)

# 3. Crediário (logística)
r = np.random.default_rng(21); n = 1000
atr = r.gamma(1.6, 9, n).round().clip(0, 90); comp = r.beta(2.5, 5, n) * 100; tempo = r.gamma(2, 18, n).round().clip(1, 120)
p = sig(-2.75 + .06 * atr + .035 * comp - .018 * tempo); y = (r.random(n) < p).astype(int)
pd.DataFrame({"cliente": [f"K{i:04d}" for i in range(1, n + 1)], "atraso_dias": atr.astype(int), "renda_comprometida": comp.round(1), "meses_cadastro": tempo.astype(int), "inadimplente": y}).to_csv(D + "crediario.csv", index=False)

# 4. Clube de vantagens (cancelamento): classe rara
r = np.random.default_rng(33); n = 3000
mc = r.gamma(2, 11, n).round().clip(1, 72); cm = r.poisson(3, n); ds = r.gamma(1.5, 14, n).round().clip(0, 120); rec = r.poisson(.5, n); app = (r.random(n) < .55).astype(int); cup = r.poisson(1.2, n)
z = -2.35 + .035 * ds + .75 * rec - .22 * cm - .03 * mc - .3 * app + 1.7 * ((rec >= 2) & (mc < 12)) + 1.0 * ((ds > 45) & (app == 0))
y = (r.random(n) < sig(z)).astype(int)
pd.DataFrame({"cliente": [f"A{i:04d}" for i in range(1, n + 1)], "meses_clube": mc.astype(int), "compras_mes": cm, "dias_sem_comprar": ds.astype(int), "reclamacoes": rec, "usa_app": app, "cupons_mes": cup, "cancelou": y}).to_csv(D + "cancelamento.csv", index=False)
print("inadimplentes", pd.read_csv(D + "crediario.csv").inadimplente.mean(), "cancelamentos", y.mean())
