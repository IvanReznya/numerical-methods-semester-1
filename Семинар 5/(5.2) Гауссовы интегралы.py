import numpy as np
from numpy.polynomial.hermite import hermgauss

N = 100
a = 4


def f(x):
    return a ** (-5 / 2) * x**4


def Gauss_Hermite(f, N):
    nodes, weight = hermgauss(N)
    res = 0
    for i in range(N):
        res += f(nodes[i]) * weight[i]
    return res


print("Метод Гаусса-Эрмита: ", Gauss_Hermite(f, N))
print("Реальное значение: ", 3 / 4 * a ** (-5 / 2) * np.sqrt(np.pi))
