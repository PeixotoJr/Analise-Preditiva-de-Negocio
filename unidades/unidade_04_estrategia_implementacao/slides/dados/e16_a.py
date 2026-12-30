import pandas as pd, numpy as np, joblib
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
clube = pd.read_csv("cancelamento.csv")
x = ["meses_clube", "compras_mes", "dias_sem_comprar", "reclamacoes", "usa_app", "cupons_mes"]
modelo = make_pipeline(StandardScaler(), LogisticRegression()).fit(clube[x], clube["cancelou"])
joblib.dump({"modelo": modelo, "colunas": x, "versao": "2026-12", "limiar": 0.222}, "modelo_clube.joblib")
