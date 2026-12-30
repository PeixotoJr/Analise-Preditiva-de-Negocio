recente, depois = uso[uso["mes"].isin([9, 10])], uso[uso["mes"] >= 11]
desafiante = make_pipeline(StandardScaler(), LogisticRegression()).fit(recente[x], recente["cancelou"])
for nome, m in {"Modelo em uso": modelo, "Desafiante": desafiante}.items():
    auc = roc_auc_score(depois["cancelou"], m.predict_proba(depois[x])[:, 1])
    print(f"{nome:14s} AUC nos meses 11 e 12: {auc:.2f}")
