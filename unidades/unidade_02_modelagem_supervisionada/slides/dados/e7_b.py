from sklearn.ensemble import RandomForestClassifier
floresta = RandomForestClassifier(n_estimators=300, min_samples_leaf=10, random_state=42).fit(Xtr, ytr)
imp = pd.Series(floresta.feature_importances_, index=x).sort_values(ascending=False)
print(imp.round(2).to_string())
