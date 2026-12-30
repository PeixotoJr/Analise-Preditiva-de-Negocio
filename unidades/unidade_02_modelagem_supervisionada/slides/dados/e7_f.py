from sklearn.model_selection import StratifiedKFold, cross_val_score
cv = StratifiedKFold(5, shuffle=True, random_state=42)
for nome, m in modelos.items():
    auc = cross_val_score(m, Xtr, ytr, cv=cv, scoring="roc_auc")
    print(f"{nome:11s} {auc.round(2)}  media={auc.mean():.3f} desvio={auc.std():.3f}")
