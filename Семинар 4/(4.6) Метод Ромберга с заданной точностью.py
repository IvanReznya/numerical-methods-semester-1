import numpy as np


def f(x):
    return np.sin(1 / x)


def T_loop(f, a, b, N):
    T = f(a) + f(b)
    h = (b - a) / (N - 1)
    for i in range(1, N - 1):
        T += 2 * f(a + i * h)
    T = T * h / 2
    return T


def Romberg(f, a, b, eps):
    matrix = []
    for i in range(10):
        arr = []
        R_i1 = T_loop(f, a, b, 2 ** (i + 1))
        arr.append(R_i1)
        for j in range(i):
            R_ij = arr[-1] + 1 / (np.pow(4, j + 1) - 1) * (
                arr[-1] - matrix[i - 1][j - 1]
            )
            arr.append(R_ij)
        if (i > 0) and (abs(arr[-1] - matrix[i - 1][-1]) < eps):
            return arr[-1]
        matrix.append(arr)


print(Romberg(f, 0.1, 2, 1e-4))
