import matplotlib.pyplot as plt
import numpy as np

N_max = 10
x_0 = 0.2
a = 10
b = 6


def f(x):
    return 1 / (b * x) - 1


def df(x):
    return -1 / (b * x**2)


def Newton(f, df, x_0, N_max):
    x = x_0
    for i in range(0, N_max + 1):
        x = x - (f(x) / df(x))
    return x


X = np.arange(-10, 10, 0.01)
plt.plot(X, f(X))
plt.xlim(-10, 10)
plt.ylim(-0.5 * np.pi, 0.5 * np.pi)
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.grid()
plt.scatter(x=Newton(f, df, x_0, N_max), y=0, color="red")
res = a * Newton(f, df, x_0, N_max)
print(res)
plt.show()
