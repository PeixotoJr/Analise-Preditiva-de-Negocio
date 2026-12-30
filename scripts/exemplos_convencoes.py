"""Calcula os exemplos de docs/convencoes-de-calculo.md. Uso na raiz: python scripts/exemplos_convencoes.py"""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.decomposition import PCA
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict, cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier


def calcula():
    r = {}
    vendas = pd.Series([10, 12, 11, 13, 12, 40])
    r["desvio_n"] = float(np.std(vendas))
    r["desvio_n1"] = float(vendas.std())
    r["z_n"] = float((40 - vendas.mean()) / np.std(vendas))
    r["z_n1"] = float((40 - vendas.mean()) / vendas.std())
    r["quartis"] = [float(q) for q in vendas.quantile([.25, .75])]

    m = pd.read_csv("datasets/municipios.csv").set_index("municipio")
    pad = StandardScaler().fit_transform(m)
    pca = PCA().fit(pad)
    r["n_municipios"], r["n_variaveis"] = m.shape
    r["soma_autovalores"] = float(pca.explained_variance_.sum())
    r["acumulada"] = [float(v) for v in pca.explained_variance_ratio_.cumsum()[:3]]
    cargas = pca.components_[0]
    sinal = np.sign(cargas.sum())
    i = m.index.get_loc("M061")
    r["m061_exata"] = float(pca.transform(pad)[i, 0] * sinal)
    r["m061_mao"] = float((np.round(cargas * sinal, 2) * np.round(pad[i], 2)).sum())

    c = pd.read_csv("datasets/crediario.csv")
    X, y = c[["atraso_dias", "renda_comprometida", "meses_cadastro"]], c.inadimplente
    a, b, ya, yb = train_test_split(X, y, test_size=.3, random_state=42, stratify=y)
    for nome, mod in {"sem": LogisticRegression(C=1e6, max_iter=5000), "padrao": make_pipeline(StandardScaler(), LogisticRegression())}.items():
        k = mod.fit(a, ya)
        p = k.predict_proba(b)[:, 1] >= .5
        r[f"logistica_{nome}"] = [int((p & (yb == 1)).sum()), int((p & (yb == 0)).sum())]

    d = pd.read_csv("datasets/cancelamento.csv")
    X, y = d.drop(columns=["cliente", "cancelou"]), d.cancelou
    a, b, ya, yb = train_test_split(X, y, test_size=.3, random_state=42, stratify=y)
    cv = StratifiedKFold(5, shuffle=True, random_state=42)
    arv = DecisionTreeClassifier(max_depth=4, random_state=42)
    r["auc_juntas"] = float(roc_auc_score(ya, cross_val_predict(arv, a, ya, cv=cv, method="predict_proba")[:, 1]))
    r["auc_media"] = float(cross_val_score(arv, a, ya, cv=cv, scoring="roc_auc").mean())
    return r


if __name__ == "__main__":
    for k, v in calcula().items():
        print(f"{k:18s}", v if isinstance(v, int) else np.round(v, 4))
