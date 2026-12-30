import pandas as pd, numpy as np
from sklearn.model_selection import train_test_split, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
clube = pd.read_csv("cancelamento.csv")
x = ["meses_clube", "compras_mes", "dias_sem_comprar", "reclamacoes", "usa_app", "cupons_mes"]
Xtr, Xte, ytr, yte = train_test_split(clube[x], clube["cancelou"], test_size=0.3,
                                      stratify=clube["cancelou"], random_state=42)
modelo = make_pipeline(StandardScaler(), LogisticRegression()).fit(Xtr, ytr)
prob = modelo.predict_proba(Xte)[:, 1]               # chance de cancelar de cada cliente do teste
