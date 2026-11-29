import numpy as np
from numpy.polynomial.hermite import hermgauss

N = 200


def f(x):
    return 1 / (1 + x**2) * np.exp(x**2)


def Gauss_Hermite(f, N):
    nodes, weight = hermgauss(N)
    res = 0
    for i in range(N):
        res += f(nodes[i]) * weight[i]
    return res


print("Метод Гаусса-Эрмита: ", Gauss_Hermite(f, N))
