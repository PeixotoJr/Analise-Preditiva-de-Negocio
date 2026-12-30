from sklearn.linear_model import LogisticRegression
from sklearn.metrics import recall_score, precision_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
for pesos in [None, "balanced"]:
    m = make_pipeline(StandardScaler(), LogisticRegression(class_weight=pesos)).fit(Xtr, ytr)
    c = m.predict(Xte)
    print(f"{str(pesos):9s} avisados={c.sum():3d} precisao={precision_score(yte, c):.2f} recall={recall_score(yte, c):.2f}")
