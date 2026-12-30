import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
cred = pd.read_csv("crediario.csv")
x = ["atraso_dias", "renda_comprometida", "meses_cadastro"]
Xtr, Xte, ytr, yte = train_test_split(cred[x], cred["inadimplente"], test_size=0.3,
                                      stratify=cred["inadimplente"], random_state=42)
logit = LogisticRegression(C=1e6, max_iter=5000).fit(Xtr, ytr)   # C alto: sem penalização
print("Intercepto", logit.intercept_.round(2), "| Coeficientes", logit.coef_[0].round(3))
