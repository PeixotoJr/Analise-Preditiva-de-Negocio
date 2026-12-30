from sklearn.model_selection import cross_val_predict
prob = cross_val_predict(gs.best_estimator_, Xtr, ytr, cv=cv, method="predict_proba")[:, 1]
def custo(y, p, limiar, fn=500, fp=50):
    aviso = p >= limiar
    return fn * ((y == 1) & ~aviso).sum() + fp * ((y == 0) & aviso).sum()
limiares = np.arange(0.02, 0.61, 0.01)
melhor = min(limiares, key=lambda l: custo(ytr, prob, l))
ptest = gs.best_estimator_.predict_proba(Xte)[:, 1]
print("Limiar de menor custo no treino:", round(melhor, 2))
for l in [0.5, melhor]:
    print(f"Teste, limiar {l:.2f}: custo = {custo(yte, ptest, l)} reais", "| avisados:", (ptest >= l).sum())
print(f"Sem ação: {500 * yte.sum()} reais")
