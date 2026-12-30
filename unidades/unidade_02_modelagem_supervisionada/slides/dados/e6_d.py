from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
for k in [1, 5, 15, 45, 151]:
    knn = make_pipeline(StandardScaler(), KNeighborsClassifier(k)).fit(Xtr, ytr)
    print(f"K={k:3d}  treino={knn.score(Xtr, ytr):.2f}  teste={knn.score(Xte, yte):.2f}")
