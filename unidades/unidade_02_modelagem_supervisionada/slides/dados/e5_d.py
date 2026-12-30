import numpy as np
from sklearn.model_selection import KFold, TimeSeriesSplit, cross_val_score
from sklearn.neighbors import KNeighborsRegressor
X = np.arange(len(vendas)).reshape(-1, 1)            # a única variável é o tempo
modelo = KNeighborsRegressor(n_neighbors=2)
esquemas = {"Embaralhada": KFold(5, shuffle=True, random_state=42), "Temporal": TimeSeriesSplit(5)}
for nome, cv in esquemas.items():
    mae = -cross_val_score(modelo, X, vendas, cv=cv, scoring="neg_mean_absolute_error")
    print(f"{nome:12s} MAE = {mae.mean():.1f}")
