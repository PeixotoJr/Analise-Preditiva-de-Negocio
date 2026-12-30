import numpy as np
for nome, b in zip(x, logit.coef_[0]):
    print(f"{nome:19s} razão de chances para +10: {np.exp(10 * b):.2f}")
