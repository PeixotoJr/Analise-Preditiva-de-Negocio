from sklearn.tree import DecisionTreeClassifier, export_text
clube = pd.read_csv("cancelamento.csv")
xc = ["meses_clube", "compras_mes", "dias_sem_comprar", "reclamacoes", "usa_app", "cupons_mes"]
Ctr, Cte, ctr, cte = train_test_split(clube[xc], clube["cancelou"], test_size=0.3,
                                      stratify=clube["cancelou"], random_state=42)
arvore = DecisionTreeClassifier(max_depth=2, min_samples_leaf=40, random_state=42).fit(Ctr, ctr)
print(export_text(arvore, feature_names=xc, show_weights=True, decimals=1))
