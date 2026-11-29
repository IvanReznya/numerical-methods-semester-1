import matplotlib.pyplot as plt
import numpy as np

N_max = 1000
x_0 = 1


def f(x):
    return np.arctan(x)


def df(x):
    return 1 / (1 + x**2)


def Newton(f, df, x_0, N_max):
    x = np.zeros(N_max)
    x[0] = x_0

    for i in range(1, N_max):
        if abs(df(x[i - 1])) < 1e-12:
            return x[i - 1]
        else:
            x[i] = x[i - 1] - (f(x[i - 1]) / df(x[i - 1]))
    return x[N_max - 1]


X = np.arange(-10, 10, 0.01)
plt.plot(X, f(X))
plt.xlim(-10, 10)
plt.ylim(-0.5 * np.pi, 0.5 * np.pi)
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.grid()
plt.scatter(x=Newton(f, df, x_0, N_max), y=0, color="red")
print(Newton(f, df, x_0, N_max))
plt.show()
