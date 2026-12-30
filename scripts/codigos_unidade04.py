# Códigos dos slides da Unidade IV (encontros 14 a 17). Cada célula "# %%" vira dois arquivos em slides/dados:
# o código (.py) e a saída real (.txt). Execute com scripts/executa_codigos.py.

# %% e14_a
import pandas as pd, numpy as np
from sklearn.model_selection import train_test_split, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
clube = pd.read_csv("cancelamento.csv")
x = ["meses_clube", "compras_mes", "dias_sem_comprar", "reclamacoes", "usa_app", "cupons_mes"]
Xtr, Xte, ytr, yte = train_test_split(clube[x], clube["cancelou"], test_size=0.3,
                                      stratify=clube["cancelou"], random_state=42)
modelo = make_pipeline(StandardScaler(), LogisticRegression()).fit(Xtr, ytr)
prob = modelo.predict_proba(Xte)[:, 1]               # chance de cancelar de cada cliente do teste

# %% e14_b
custo, eficacia, valor = 20, 0.30, 300               # oferta, chance de convencer, cliente retido
def resultado(y, oferecer):                          # reais: ganho esperado menos custo
    return eficacia * valor * y[oferecer].sum() - custo * oferecer.sum()

y = yte.values
regra = Xte["dias_sem_comprar"].values > 30          # regra que a rede usa hoje
opcoes = {"Ninguem": prob > 1, "Todos": prob >= 0, "Regra atual": regra, "Modelo, 0,22": prob >= 0.222}
for nome, o in opcoes.items():
    print(f"{nome:13s} ofertas={o.sum():3d}  cancelariam={y[o].sum():2d}  R$ {resultado(y, o):7.0f}")

# %% e14_c
print("eficácia   limiar   ofertas   resultado")
for eficacia in [0.05, 0.10, 0.20, 0.30, 0.40]:
    limiar = custo / (eficacia * valor)              # ponto de equilíbrio
    o = prob >= limiar
    print(f"{eficacia:7.0%} {limiar:8.2f} {o.sum():9d}   R$ {resultado(y, o):6.0f}")
eficacia = 0.30

# %% e15_a
import pandas as pd
import matplotlib.pyplot as plt
clube = pd.read_csv("cancelamento.csv")
sinais = {"Mais de 45 dias sem comprar": clube["dias_sem_comprar"] > 45,
          "Duas ou mais reclamações": clube["reclamacoes"] >= 2,
          "Menos de um ano de clube": clube["meses_clube"] < 12, "Média do clube": clube["cancelou"] >= 0}
imp = pd.Series({nome: 100 * clube.loc[s, "cancelou"].mean() for nome, s in sinais.items()}).sort_values()
cores = ["#B0B7C3"] * 2 + ["#D96C00"] * 2            # cor forte só para o que importa
fig, eixo = plt.subplots(figsize=(7, 2.6))
eixo.barh(imp.index, imp, color=cores)
for i, v in enumerate(imp): eixo.text(v + 0.4, i, f"{v:.0f}%", va="center")
eixo.set_title("Quem reclama ou some cancela muito mais que a média", loc="left", weight="bold")
eixo.set_xticks([]); eixo.spines[:].set_visible(False)
fig.tight_layout(); fig.savefig("grafico_sinais.pdf")
print(imp.round(1).to_dict())

# %% e15_b
estoque = pd.read_csv("estoque_lojas.csv")
estoque["dias"] = estoque["estoque"] / estoque["venda_prevista_dia"]   # dias de cobertura
prazo = 5                                            # a reposição leva 5 dias
estoque["situacao"] = pd.cut(estoque["dias"], [0, prazo, 12, 99], labels=["REPOR JA", "ok", "sobra"])
print(estoque.sort_values("dias").round(1).to_string(index=False))

# %% e15_c
painel = pd.read_csv("previsto_realizado.csv", parse_dates=["mes"])
painel["erro_%"] = 100 * (painel["realizado_mil"] - painel["previsto_mil"]) / painel["realizado_mil"]
painel["mape_3m"] = painel["erro_%"].abs().rolling(3).mean()          # média móvel de 3 meses
print(painel.tail(5).round(1).to_string(index=False))
print("MAPE do ano:", painel["erro_%"].abs().mean().round(1), "%")

# %% e16_a
import pandas as pd, numpy as np, joblib
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
clube = pd.read_csv("cancelamento.csv")
x = ["meses_clube", "compras_mes", "dias_sem_comprar", "reclamacoes", "usa_app", "cupons_mes"]
modelo = make_pipeline(StandardScaler(), LogisticRegression()).fit(clube[x], clube["cancelou"])
joblib.dump({"modelo": modelo, "colunas": x, "versao": "2026-12", "limiar": 0.222}, "modelo_clube.joblib")

# %% e16_b
novos = pd.read_csv("clientes_mes.csv")              # chegou do sistema neste mês
limites = {"meses_clube": (0, 120), "compras_mes": (0, 60), "dias_sem_comprar": (0, 365),
           "reclamacoes": (0, 50), "usa_app": (0, 1), "cupons_mes": (0, 60)}
ruins = pd.Series(False, index=novos.index)
for coluna, (menor, maior) in limites.items():
    problema = ~novos[coluna].between(menor, maior)  # pega também os ausentes
    ruins |= problema
    if problema.any(): print(coluna, "->", problema.sum(), "linha(s) com problema")
print(f"{ruins.sum()} de {len(novos)} clientes vão para conferência")

# %% e16_c
pacote = joblib.load("modelo_clube.joblib")          # só abra arquivos de origem confiável
bons = novos[~ruins].copy()
bons["risco"] = pacote["modelo"].predict_proba(bons[pacote["colunas"]])[:, 1]
lista = bons[bons["risco"] >= pacote["limiar"]].sort_values("risco", ascending=False)
lista.to_excel("lista_do_mes.xlsx", index=False)     # planilha para a equipe de relacionamento
print(len(lista), "clientes na lista")
print(lista[["cliente", "dias_sem_comprar", "reclamacoes", "risco"]].head(4).round(2))

# %% e16_d
from sklearn.metrics import roc_auc_score
def psi(antes, agora):                               # índice de estabilidade da população
    cortes = np.quantile(antes, [0.2, 0.4, 0.6, 0.8])
    a, b = (np.bincount(np.searchsorted(cortes, v), minlength=5) / len(v) for v in (antes, agora))
    return ((b - a) * np.log(b / a)).sum()

uso = pd.read_csv("clube_em_uso.csv")
painel = pd.DataFrame({mes: {"AUC": roc_auc_score(d["cancelou"], modelo.predict_proba(d[x])[:, 1]),
                             "PSI": psi(clube["dias_sem_comprar"], d["dias_sem_comprar"])}
                       for mes, d in uso.groupby("mes")})
print(painel.round(2).to_string())                   # uma coluna por mês de uso
alerta = (painel.loc["AUC"] < 0.72) | (painel.loc["PSI"] > 0.25)
print("Alerta nos meses:", painel.columns[alerta].tolist())

# %% e16_e
recente, depois = uso[uso["mes"].isin([9, 10])], uso[uso["mes"] >= 11]
desafiante = make_pipeline(StandardScaler(), LogisticRegression()).fit(recente[x], recente["cancelou"])
for nome, m in {"Modelo em uso": modelo, "Desafiante": desafiante}.items():
    auc = roc_auc_score(depois["cancelou"], m.predict_proba(depois[x])[:, 1])
    print(f"{nome:14s} AUC nos meses 11 e 12: {auc:.2f}")

# %% e17_a
import pandas as pd, numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
cred = pd.read_csv("credito_regioes.csv")
treino, teste = train_test_split(cred, test_size=0.4, random_state=42, stratify=cred["regiao"])
def aprovar(colunas, limite=0.20):                   # aprova quem tem risco abaixo de 20%
    m = make_pipeline(StandardScaler(), LogisticRegression()).fit(treino[colunas], treino["marcado_inadimplente"])
    return m.predict_proba(teste[colunas])[:, 1] < limite, m

x1 = ["renda", "atraso_dias", "meses_emprego", "distancia_centro_km"]     # a região fica de fora
ok1, m1 = aprovar(x1)
taxa = pd.Series(ok1).groupby(teste["regiao"].values).mean()
print("Aprovados:", taxa.round(2).to_dict(), "| razão B/A =", round(taxa["B"] / taxa["A"], 2))

# %% e17_b
x2 = ["renda", "atraso_dias", "meses_emprego"]       # sem a distância, que "denuncia" a região
ok2, m2 = aprovar(x2)
bons = teste["pagou_de_fato"].values == 1
for nome, ok in {"Com distância": ok1, "Sem distância": ok2}.items():
    t = pd.DataFrame({"r": teste["regiao"].values, "ok": ok, "recusado": ~ok}); q = t.groupby("r")["ok"].mean()
    erro = t[bons].groupby("r")["recusado"].mean()
    print(f"{nome}: razão={q['B'] / q['A']:.2f} | bons recusados: A={erro['A']:.0%} B={erro['B']:.0%}",
          f"| calote entre aprovados={1 - bons[ok].mean():.1%} | aprovados={ok.mean():.0%}")

# %% e17_c
cliente = pd.DataFrame([{"renda": 1900, "atraso_dias": 21, "meses_emprego": 8}])
z = m2[0].transform(cliente)[0]                      # cliente na escala do modelo
peso = pd.Series(m2[1].coef_[0] * z, index=x2)       # pontos que cada variável soma ou tira
print("Risco:", round(m2.predict_proba(cliente)[0, 1], 2))
print(peso.sort_values(ascending=False).round(2).to_string())

# %% e17_d
pessoas = pd.read_csv("pesquisa_sem_nome.csv")
def sozinhos(d, chaves):                             # quantos são únicos na combinação
    return (d.groupby(chaves, observed=True)["renda"].transform("size") == 1).mean()

pessoas["faixa"] = pd.cut(pessoas["idade"], [17, 39, 59, 80])
pessoas["zona"] = "Zona " + (pessoas["bairro"].str[-2:].astype(int) % 5 + 1).astype(str)
print(f"Bairro + sexo + idade:  {sozinhos(pessoas, ['bairro', 'sexo', 'idade']):.0%} são únicos")
print(f"Bairro + sexo + faixa:  {sozinhos(pessoas, ['bairro', 'sexo', 'faixa']):.0%}")
print(f"Zona   + sexo + faixa:  {sozinhos(pessoas, ['zona', 'sexo', 'faixa']):.0%}")
