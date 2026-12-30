from sklearn.metrics import roc_auc_score
def psi(antes, agora):                               # índice de estabilidade da população
    cortes = np.quantile(antes, [0.2, 0.4, 0.6, 0.8])
    a, b = (np.bincount(np.searchsorted(cortes, v), minlength=5) / len(v) for v in (antes, agora))
    return ((b - a) * np.log(b / a)).sum()

uso = pd.read_csv("clube_em_uso.csv")
painel = pd.DataFrame({mes: {"AUC": roc_auc_score(d["cancelou"], modelo.predict_proba(d[x])[:, 1]),
                             "PSI": psi(clube["dias_sem_comprar"], d["dias_sem_comprar"])}
                       for mes, d in uso.groupby("mes")})
print(painel.round(2).to_string())                   # uma coluna por mês de uso
alerta = (painel.loc["AUC"] < 0.72) | (painel.loc["PSI"] > 0.25)
print("Alerta nos meses:", painel.columns[alerta].tolist())
