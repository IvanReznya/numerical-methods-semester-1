import numpy as np


def f_1(x):
    return np.exp(x)


def f_2(x):
    return np.sin(8 * x) ** 4


def f_3(x):
    return np.sqrt(x)


def trap(f, a, b, N):
    h = (b - a) / N
    res = f(a) + f(b)
    x = np.arange(a, b + h, h)
    for i in range(1, N):
        res += 2 * f(x[i])

    return res * h / 2


def Romberg_fith_trap(f, a, b, n):
    R = np.zeros((n, n))
    for i in range(n):
        R[i, 0] = trap(f, a, b, 2**i)
    for k in range(0, n):
        for j in range(1, k + 1):
            R[k, j] = R[k, j - 1] + 1 / (4**j - 1) * (R[k, j - 1] - R[k - 1, j - 1])
    return R


print("$f(x) = e^x$\n", Romberg_fith_trap(f_1, 0, 1, 6))
print("$f(x) = sin^4(8x)$\n", Romberg_fith_trap(f_2, 0, 2 * np.pi, 6))
print("$f(x) = sqrt(x)$\n", Romberg_fith_trap(f_3, 0, 1, 6))
