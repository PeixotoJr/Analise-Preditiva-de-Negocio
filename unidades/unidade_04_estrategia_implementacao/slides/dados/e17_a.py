import pandas as pd, numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
cred = pd.read_csv("credito_regioes.csv")
treino, teste = train_test_split(cred, test_size=0.4, random_state=42, stratify=cred["regiao"])
def aprovar(colunas, limite=0.20):                   # aprova quem tem risco abaixo de 20%
    m = make_pipeline(StandardScaler(), LogisticRegression()).fit(treino[colunas], treino["marcado_inadimplente"])
    return m.predict_proba(teste[colunas])[:, 1] < limite, m

x1 = ["renda", "atraso_dias", "meses_emprego", "distancia_centro_km"]     # a região fica de fora
ok1, m1 = aprovar(x1)
taxa = pd.Series(ok1).groupby(teste["regiao"].values).mean()
print("Aprovados:", taxa.round(2).to_dict(), "| razão B/A =", round(taxa["B"] / taxa["A"], 2))
