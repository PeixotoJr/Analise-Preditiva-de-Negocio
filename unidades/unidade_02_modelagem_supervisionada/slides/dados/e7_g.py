from sklearn.linear_model import RidgeCV, LassoCV, LinearRegression
import numpy as np
lojas = pd.read_csv("lojas.csv"); lojas["shopping"] = (lojas["tipo_ponto"] == "shopping").astype(int)
xl = ["area_m2", "vagas", "fluxo_dia", "divulgacao_mil", "shopping", "idade_gerente", "dist_praia_km"]
Z = StandardScaler().fit_transform(lojas[xl]); y = lojas["faturamento_mil"]
tab = pd.DataFrame({"MQO": LinearRegression().fit(Z, y).coef_,
                    "Ridge": RidgeCV(np.logspace(-2, 3, 30)).fit(Z, y).coef_,
                    "Lasso": LassoCV(cv=5, random_state=42).fit(Z, y).coef_}, index=xl)
print(tab.round(1).to_string())
