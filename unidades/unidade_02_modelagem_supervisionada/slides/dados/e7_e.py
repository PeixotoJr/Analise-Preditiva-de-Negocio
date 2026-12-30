for prof in [1, 2, 4, 6, 10, None]:
    a = DecisionTreeClassifier(max_depth=prof, random_state=42).fit(Xtr, ytr)
    tr, te = (roc_auc_score(y, a.predict_proba(X)[:, 1]) for X, y in [(Xtr, ytr), (Xte, yte)])
    print(f"profundidade={str(prof):4s} AUC treino={tr:.2f} fora do treino={te:.2f}")
