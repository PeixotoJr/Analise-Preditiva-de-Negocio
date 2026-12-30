import pandas as pd
from sklearn.model_selection import train_test_split
clube = pd.read_csv("cancelamento.csv")
x = ["meses_clube", "compras_mes", "dias_sem_comprar", "reclamacoes", "usa_app", "cupons_mes"]
Xtr, Xte, ytr, yte = train_test_split(clube[x], clube["cancelou"], test_size=0.3,
                                      stratify=clube["cancelou"], random_state=42)
print("Cancelamentos:", round(100 * clube["cancelou"].mean(), 1), "% | teste:", len(yte), "clientes,", yte.sum(), "cancelam")
