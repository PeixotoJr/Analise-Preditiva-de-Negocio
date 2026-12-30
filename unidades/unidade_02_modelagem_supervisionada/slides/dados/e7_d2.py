from sklearn.metrics import roc_auc_score
def risco(m, X):
    return m.predict_proba(X)[:, 1] if hasattr(m, "predict_proba") else m.decision_function(X)

for nome, m in modelos.items():
    p = pd.Series(risco(m.fit(Xtr, ytr), Xte))
    avisar = p.rank(method="first", ascending=False) <= 150   # os 150 de maior risco
    vp = (avisar.values & (yte.values == 1)).sum()
    print(f"{nome:12s} AUC={roc_auc_score(yte, p):.2f}  precisao={vp / 150:.2f}  recall={vp / yte.sum():.2f}")
