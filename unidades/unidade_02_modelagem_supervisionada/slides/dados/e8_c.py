import statsmodels.formula.api as smf
lojas = pd.read_csv("lojas.csv")
formulas = {"A": "faturamento_mil ~ divulgacao_mil",
            "B": "faturamento_mil ~ divulgacao_mil + fluxo_dia + area_m2 + tipo_ponto",
            "C": "faturamento_mil ~ divulgacao_mil + fluxo_dia + area_m2 + tipo_ponto + idade_gerente + dist_praia_km + vagas"}
for nome, f in formulas.items():
    m = smf.ols(f, lojas).fit()
    print(f"{nome}: AIC={m.aic:.1f}  BIC={m.bic:.1f}")
