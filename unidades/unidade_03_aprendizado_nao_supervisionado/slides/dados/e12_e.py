dia = pd.read_csv("vendas_diarias.csv", parse_dates=["data"]).set_index("data")
v = dia["vendas_mil"]
z = (v - v.mean()) / v.std()
q1, q3 = v.quantile([.25, .75])
fora = (v < q1 - 1.5 * (q3 - q1)) | (v > q3 + 1.5 * (q3 - q1))
print("Z-score:", (z.abs() > 3).sum(), "dia(s) |", [f"{d:%d/%m}" for d in v[z.abs() > 3].index])
print("IQR:    ", fora.sum(), "dia(s) |", [f"{d:%d/%m}" for d in v[fora].index])
