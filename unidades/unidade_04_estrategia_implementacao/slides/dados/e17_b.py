x2 = ["renda", "atraso_dias", "meses_emprego"]       # sem a distância, que "denuncia" a região
ok2, m2 = aprovar(x2)
bons = teste["pagou_de_fato"].values == 1
for nome, ok in {"Com distância": ok1, "Sem distância": ok2}.items():
    t = pd.DataFrame({"r": teste["regiao"].values, "ok": ok, "recusado": ~ok}); q = t.groupby("r")["ok"].mean()
    erro = t[bons].groupby("r")["recusado"].mean()
    print(f"{nome}: razão={q['B'] / q['A']:.2f} | bons recusados: A={erro['A']:.0%} B={erro['B']:.0%}",
          f"| calote entre aprovados={1 - bons[ok].mean():.1%} | aprovados={ok.mean():.0%}")
