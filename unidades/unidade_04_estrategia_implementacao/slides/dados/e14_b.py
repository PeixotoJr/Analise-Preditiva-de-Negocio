custo, eficacia, valor = 20, 0.30, 300               # oferta, chance de convencer, cliente retido
def resultado(y, oferecer):                          # reais: ganho esperado menos custo
    return eficacia * valor * y[oferecer].sum() - custo * oferecer.sum()

y = yte.values
regra = Xte["dias_sem_comprar"].values > 30          # regra que a rede usa hoje
opcoes = {"Ninguem": prob > 1, "Todos": prob >= 0, "Regra atual": regra, "Modelo, 0,22": prob >= 0.222}
for nome, o in opcoes.items():
    print(f"{nome:13s} ofertas={o.sum():3d}  cancelariam={y[o].sum():2d}  R$ {resultado(y, o):7.0f}")
