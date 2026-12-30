import pandas as pd, numpy as np
from sklearn.ensemble import IsolationForest
t = pd.read_csv("transacoes.csv")
x = ["valor", "hora", "distancia_km", "compras_no_dia"]
floresta = IsolationForest(n_estimators=300, random_state=42).fit(t[x])
t["suspeita"] = -floresta.score_samples(t[x])        # maior = mais estranha
print(t.nlargest(4, "suspeita")[["compra"] + x + ["suspeita"]].round(2).to_string(index=False))
