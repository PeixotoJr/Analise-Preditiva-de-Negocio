"""Unidade IV: cria as bases sintéticas dos encontros 15 a 17. Executar na raiz: python scripts/gera_bases_unidade04.py
O encontro 14 usa cancelamento.csv e o 15 usa vendas_mensais.csv, da Unidade II."""
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
D = "datasets/"; sig = lambda z: 1 / (1 + np.exp(-z))

# 1. Previsto x realizado em 2026: SARIMA com campanha do encontro 5, um mês à frente
from statsmodels.tsa.statespace.sarimax import SARIMAX
s = pd.read_csv(D + "vendas_mensais.csv", index_col="mes", parse_dates=True).asfreq("MS"); y, c = np.log(s.vendas_mil), s.campanha; p = []
for i in range(60, 72): p.append(np.exp(SARIMAX(y[:i], exog=c[:i], order=(0, 1, 1), seasonal_order=(0, 1, 1, 12)).fit(disp=False, maxiter=200).forecast(1, exog=c[i:i + 1]).iloc[0]))
pd.DataFrame({"mes": s.index[60:].strftime("%Y-%m-%d"), "previsto_mil": np.round(p, 1), "realizado_mil": s.vendas_mil[60:].values}).to_csv(D + "previsto_realizado.csv", index=False)

# 2. Estoque de água de coco em 10 lojas (unidades)
r = np.random.default_rng(15); v = r.integers(18, 60, 10); cob = np.array([9.5, 3.1, 6.8, 12.4, 2.2, 7.7, 5.4, 15.0, 4.1, 8.3])
pd.DataFrame({"loja": ["Centro", "Aldeota", "Messejana", "Parangaba", "Meireles", "Maraponga", "Cocó", "Barra", "Iracema", "Montese"], "estoque": (v * cob).round().astype(int), "venda_prevista_dia": v}).to_csv(D + "estoque_lojas.csv", index=False)

# 3. Clube de vantagens em uso: 12 meses, com um concorrente novo a partir do mês 7
def clube(n, r, fase=0):
    mc = r.gamma(2, 11, n).round().clip(1, 72); cm = r.poisson(3 - .5 * fase, n); ds = r.gamma(1.5, 14 + 14 * fase, n).round().clip(0, 120); rec = r.poisson(.5, n); app = (r.random(n) < .55).astype(int); cup = r.poisson(1.2, n)
    z = -2.35 + .035 * (1 - .85 * fase) * ds + .75 * (1 - .5 * fase) * rec - .22 * (1 - .9 * fase) * cm - .03 * (1 - 1.9 * fase) * mc - .3 * (1 - 5 * fase) * app + 1.7 * ((rec >= 2) & (mc < 12)) * (1 - fase) + 1.0 * ((ds > 45) & (app == 0)) * (1 - fase)
    return pd.DataFrame({"meses_clube": mc.astype(int), "compras_mes": cm, "dias_sem_comprar": ds.astype(int), "reclamacoes": rec, "usa_app": app, "cupons_mes": cup, "cancelou": (r.random(n) < sig(z)).astype(int)})
r = np.random.default_rng(41); M = []
for m in range(1, 13): M.append(clube(1500, r, 0 if m < 7 else [.3, .5, .6, .65, .65, .65][m - 7]).assign(mes=m))
M = pd.concat(M, ignore_index=True); M.insert(0, "mes", M.pop("mes")); M.to_csv(D + "clube_em_uso.csv", index=False)
r = np.random.default_rng(43); N = clube(400, r).drop(columns="cancelou"); N.insert(0, "cliente", [f"N{i:03d}" for i in range(1, 401)])
N["compras_mes"] = N.compras_mes.astype(float); N.loc[[17, 203], "compras_mes"] = np.nan; N.loc[88, "dias_sem_comprar"] = -4; N.loc[301, "meses_clube"] = 640; N.to_csv(D + "clientes_mes.csv", index=False)

# 4. Pedidos de crédito em duas regiões fictícias. O risco verdadeiro depende de renda e atraso, e não da região
r = np.random.default_rng(52); n = 4000; b = r.random(n) < .4
renda = np.exp(r.normal(np.where(b, 7.65, 7.95), .42)); atr = r.gamma(1.5, np.where(b, 9.5, 8), n).round(); tempo = r.gamma(2, np.where(b, 17, 22), n).round().clip(1); dist = r.normal(np.where(b, 14, 5), 2.5, n).clip(.5)
y = (r.random(n) < sig(-2.35 + .055 * atr - .00022 * (renda - 2500) - .008 * tempo)).astype(int); hist = np.where(b & (r.random(n) < .13), 1, y)       # cobrança mais dura no passado: parte dos bons da região B virou "mau"
pd.DataFrame({"regiao": np.where(b, "B", "A"), "renda": renda.round(), "atraso_dias": atr.astype(int), "meses_emprego": tempo.astype(int), "distancia_centro_km": dist.round(1), "marcado_inadimplente": hist, "pagou_de_fato": 1 - y}).to_csv(D + "credito_regioes.csv", index=False)

# 5. Pesquisa com 1.000 pessoas fictícias, "sem nome"
r = np.random.default_rng(61); bairros = [f"Bairro {i:02d}" for i in range(1, 41)]; pb = r.dirichlet(np.ones(40) * 2)
pd.DataFrame({"bairro": r.choice(bairros, 1000, p=pb), "sexo": r.choice(["F", "M"], 1000), "idade": r.integers(18, 80, 1000), "renda": np.exp(r.normal(7.8, .5, 1000)).round(-1)}).to_csv(D + "pesquisa_sem_nome.csv", index=False)
print("bases da Unidade IV criadas")
