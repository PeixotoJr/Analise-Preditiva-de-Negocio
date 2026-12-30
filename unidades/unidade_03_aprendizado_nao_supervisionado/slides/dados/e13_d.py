import warnings; warnings.filterwarnings("ignore")
from mlxtend.frequent_patterns import apriori, association_rules
linhas = pd.read_csv("cestas.csv")
cestas = pd.crosstab(linhas["cesta"], linhas["item"]).astype(bool)   # uma coluna por item
frequentes = apriori(cestas, min_support=0.05, use_colnames=True)
print(cestas.shape, "|", len(frequentes), "conjuntos frequentes")
