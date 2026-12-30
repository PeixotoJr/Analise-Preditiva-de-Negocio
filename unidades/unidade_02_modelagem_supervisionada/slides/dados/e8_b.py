grade = {"max_depth": [3, 6, 9, None], "min_samples_leaf": [5, 20, 50], "max_features": [1, 2, 4]}
rf = RandomForestClassifier(n_estimators=100, random_state=42)
gs = GridSearchCV(rf, grade, cv=cv, scoring="roc_auc", n_jobs=-1).fit(Xtr, ytr)
rs = RandomizedSearchCV(rf, grade, n_iter=10, cv=cv, scoring="roc_auc", random_state=42, n_jobs=-1).fit(Xtr, ytr)
print("Grade:     36 combinações", gs.best_params_, round(gs.best_score_, 3))
print("Aleatória: 10 combinações", rs.best_params_, round(rs.best_score_, 3))
