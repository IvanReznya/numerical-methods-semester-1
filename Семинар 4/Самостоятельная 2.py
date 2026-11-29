import numpy as np

a = 0
b = 12
eps = 10**-6


def f(x):
    return np.sin(4 * x) / (1 + np.exp(-x))


def Trap(f, a, b, N):
    h = (b - a) / N
    res = f(a) + f(b)
    for i in range(1, N):
        res += 2 * f(a + i * h)
    return res * h / 2


def Adaptive_Trap(f, a, b, N, eps):
    T0 = Trap(f, a, b, N)
    T1 = Trap(f, a, b, 2 * N)
    if abs((T0 - T1) / 3) < eps / N:
        return T1 + (T1 - T0) / 3
    c = (a + b) / 2
    s1 = Adaptive_Trap(f, a, c, N, eps / 2)
    s2 = Adaptive_Trap(f, c, b, N, eps / 2)
    return s1 + s2


print(Adaptive_Trap(f, a, b, 6, eps))
