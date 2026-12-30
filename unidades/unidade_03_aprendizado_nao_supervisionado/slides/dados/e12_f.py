semana = v.groupby(v.index.dayofweek)                # compara cada dia com os iguais a ele
mediana = semana.transform("median")
mad = (v - mediana).abs().groupby(v.index.dayofweek).transform("median")
z_rob = 0.6745 * (v - mediana) / mad
nomes = "seg ter qua qui sex sáb dom".split()
for d, valor in v[z_rob.abs() > 5].items():
    print(f"{d:%d/%m} {nomes[d.dayofweek]}  vendeu {valor:5.1f}  normal {mediana[d]:.1f}")
