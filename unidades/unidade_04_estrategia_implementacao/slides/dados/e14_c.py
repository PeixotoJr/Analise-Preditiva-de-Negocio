print("eficácia   limiar   ofertas   resultado")
for eficacia in [0.05, 0.10, 0.20, 0.30, 0.40]:
    limiar = custo / (eficacia * valor)              # ponto de equilíbrio
    o = prob >= limiar
    print(f"{eficacia:7.0%} {limiar:8.2f} {o.sum():9d}   R$ {resultado(y, o):6.0f}")
eficacia = 0.30
