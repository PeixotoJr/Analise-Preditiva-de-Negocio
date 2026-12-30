import pandas as pd
from sklearn.linear_model import LinearRegression, Ridge
base = pd.read_csv("lojas.csv")
base["shopping"] = (base["tipo_ponto"] == "shopping").astype(int)
x = ["area_m2", "vagas", "fluxo_dia", "divulgacao_mil", "shopping"]
for alvo in x:
    outras = [c for c in x if c != alvo]
    r2 = LinearRegression().fit(base[outras], base[alvo]).score(base[outras], base[alvo])
    print(f"{alvo:15s} VIF = {1 / (1 - r2):5.1f}")
