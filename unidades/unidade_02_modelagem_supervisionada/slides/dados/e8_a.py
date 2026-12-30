import pandas as pd, numpy as np, time
from sklearn.model_selection import train_test_split, GridSearchCV, RandomizedSearchCV, StratifiedKFold
from sklearn.ensemble import RandomForestClassifier
clube = pd.read_csv("cancelamento.csv")
x = ["meses_clube", "compras_mes", "dias_sem_comprar", "reclamacoes", "usa_app", "cupons_mes"]
Xtr, Xte, ytr, yte = train_test_split(clube[x], clube["cancelou"], test_size=0.3,
                                      stratify=clube["cancelou"], random_state=42)
cv = StratifiedKFold(5, shuffle=True, random_state=42)
