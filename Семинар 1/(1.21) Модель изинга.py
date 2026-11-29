import matplotlib.pyplot as plt
import numpy as np

N = 100


def f(m, T):
    return m - np.tanh(m / T)


def df(m, T):
    return 1 - (1 / np.cosh(m / T) ** 2) / T


def Newton(f, df, x_0, N):
    x = np.zeros(N)
    x[0] = x_0
    x[1] = x[0] - f(x[0]) / df(x[0])
    n = 1
    while abs(f(x[n]) - f(x[n - 1])) > 1e-6:
        x[n + 1] = x[n] - f(x[n]) / df(x[n])
        n += 1
    return x[n]


T_range = np.linspace(0.01, 1.5, N)
m_vals = np.ones(N)

for i, T in enumerate(T_range):
    m_vals[i] = Newton(lambda m: f(m, T), lambda m: df(m, T), m_vals[i - 1], N)

plt.plot(T_range, m_vals, color="red")
plt.axhline(y=0, color="black")
plt.axvline(x=0, color="black")
plt.xlabel("T")
plt.ylabel("m(T)")

plt.grid()
plt.show()
