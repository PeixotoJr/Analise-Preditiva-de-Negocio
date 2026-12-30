from sklearn.naive_bayes import GaussianNB
from sklearn.svm import SVC
modelos = {"Logistica": logit,
           "KNN": make_pipeline(StandardScaler(), KNeighborsClassifier(45)),
           "Naive Bayes": GaussianNB(),
           "Arvore": DecisionTreeClassifier(max_depth=4, min_samples_leaf=40, random_state=42),
           "SVM": make_pipeline(StandardScaler(), SVC(kernel="linear", class_weight="balanced"))}
for nome, m in modelos.items():
    m.fit(Xtr, ytr)
    risco = m.decision_function(Xte) if nome == "SVM" else m.predict_proba(Xte)[:, 1]
    mais_arriscados = np.argsort(-risco, kind="stable")[:78]
    print(f"{nome:12s} achou {yte.values[mais_arriscados].sum()} maus pagadores entre os 78 de maior risco")
