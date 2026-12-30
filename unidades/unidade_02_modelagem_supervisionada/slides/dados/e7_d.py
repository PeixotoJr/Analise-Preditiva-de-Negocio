from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.neural_network import MLPClassifier
def esc(m): return make_pipeline(StandardScaler(), m)      # padroniza antes
modelos = {
    "Logistica": esc(LogisticRegression()), "KNN": esc(KNeighborsClassifier(45)), "Naive Bayes": GaussianNB(),
    "SVM": esc(SVC(kernel="linear", class_weight="balanced")),
    "Arvore": DecisionTreeClassifier(max_depth=4, min_samples_leaf=40, random_state=42),
    "Floresta": RandomForestClassifier(n_estimators=300, min_samples_leaf=10, random_state=42),
    "Boosting": GradientBoostingClassifier(n_estimators=100, max_depth=2, random_state=42),
    "Rede neural": esc(MLPClassifier((8,), alpha=1, max_iter=2000, random_state=42))}
