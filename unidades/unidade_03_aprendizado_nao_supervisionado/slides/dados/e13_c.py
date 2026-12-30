for n in [20, 40, 100, 200]:
    fila = t.nlargest(n, "suspeita")
    achou = fila["fraude"].sum()
    recall = achou / t["fraude"].sum()
    print(f"{n:3d} alertas ({n / len(t):.1%})  fraudes={achou}  precisão={achou / n:.0%}  recall={recall:.0%}")
