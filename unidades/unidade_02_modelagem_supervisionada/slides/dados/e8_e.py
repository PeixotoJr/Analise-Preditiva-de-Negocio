from scipy.spatial.distance import cityblock, euclidean, chebyshev, minkowski
a, b = [1, 2], [4, 6]
print("Manhattan", cityblock(a, b), "| Euclidiana", euclidean(a, b))
print("Chebyshev", chebyshev(a, b), "| Minkowski (p=3)", round(minkowski(a, b, 3), 2))
