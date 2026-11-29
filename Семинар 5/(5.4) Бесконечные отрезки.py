import numpy as np
from numpy.polynomial.laguerre import laggauss


def f(x):
    return np.cos(x**2) ** 2


def Gauss_lagger(f, N):
    nodes, weight = laggauss(N)
    res = 0
    for i in range(N):
        res += f(nodes[i]) * weight[i]
    return res


print("Метод Гаусса-Лаггера: ", Gauss_lagger(f, 100))
