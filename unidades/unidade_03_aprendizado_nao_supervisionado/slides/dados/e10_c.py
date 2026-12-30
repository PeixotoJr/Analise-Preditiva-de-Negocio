from sklearn.metrics import adjusted_rand_score
sorteio = np.random.default_rng(42)
for k in [3, 4, 5, 6]:
    original, notas = agrupar(k).labels_, []
    for i in range(30):                                  # 30 amostras com 80% dos clientes
        parte = sorteio.choice(len(Z), 240, replace=False)
        novo = agrupar(k, Z[parte], semente=i).labels_
        notas.append(adjusted_rand_score(original[parte], novo))
    print(f"K={k}  concordância média={np.mean(notas):.2f}  pior caso={min(notas):.2f}")
