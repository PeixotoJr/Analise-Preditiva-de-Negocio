candidatas = t.nlargest(100, "suspeita")             # 1. as 100 mais estranhas
por_nota = candidatas.head(40)                       # 2a. as 40 de maior nota
por_valor = candidatas.nlargest(40, "valor")         # 2b. as 40 de maior valor em risco
for nome, fila in {"Pela nota": por_nota, "Pelo valor": por_valor}.items():
    f = fila[fila["fraude"] == 1]
    print(f"{nome:10s} fraudes={len(f)}  dinheiro protegido=R$ {f['valor'].sum():.0f}")
