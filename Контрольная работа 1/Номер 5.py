import numpy as np

N = 100
x_0 = 3
h = 6.62607015 * 10 ** (-34)
k = 1.380649 * 10 ** (-23)
c = 299792458


def f(x):
    return 5 * np.exp(-x) + x - 5


def df(x):
    return -5 * np.exp(-x) + 1


def Newton(f, df, x_0, N_max):
    x = np.zeros(N_max + 1)
    x[0] = x_0
    n = 0
    while abs((x[n] - x[n + 1])) > 1e-6 and n < N_max - 1:
        if abs(df(x[n])) < 1e-6:
            return x[n]
        x[n + 1] = x[n] - f(x[n]) / df(x[n])
        n += 1
    return x[n]


res = Newton(f, df, x_0, N)
b = h * c / (k * res)

print(b)
