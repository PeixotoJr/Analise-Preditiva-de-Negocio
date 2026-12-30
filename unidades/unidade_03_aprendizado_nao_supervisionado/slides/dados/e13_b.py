from sklearn.neighbors import LocalOutlierFactor
from sklearn.svm import OneClassSVM
from sklearn.preprocessing import StandardScaler
Z = StandardScaler().fit_transform(t[x])
notas = {"Z-score (maior |z|)": np.abs(Z).max(axis=1),
         "Isolation Forest": t["suspeita"].values,
         "LOF": -LocalOutlierFactor(n_neighbors=50).fit(Z).negative_outlier_factor_,
         "One-Class SVM": -OneClassSVM(nu=0.01, gamma=0.1).fit(Z).score_samples(Z)}
for nome, nota in notas.items():
    fila = np.argsort(-nota)[:40]                    # a equipe analisa 40 por dia
    print(f"{nome:20s} fraudes entre os 40 alertas: {t['fraude'].values[fila].sum()}")
