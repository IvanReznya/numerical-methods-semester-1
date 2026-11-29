import matplotlib.pyplot as plt
import numpy as np

N_max = 100
x_0 = 8


def f_1(x):
    return x**2 - 2 * x - 3


def f_2(x):
    return (x - 2) ** 2


def df_1(x):
    return 2 * x - 2


def df_2(x):
    return 2 * (x - 2)


def Newton(f, df, x_0, N_max):
    x = np.zeros(N_max)
    x[0] = x_0

    for i in range(1, N_max):
        if abs(df(x[i - 1])) < 1e-12:
            return x, x[i - 1]
        else:
            x[i] = x[i - 1] - (f(x[i - 1]) / df(x[i - 1]))
    return x, x[N_max - 1]


N = np.arange(1, N_max + 1)
res_1, point_1 = Newton(f_1, df_1, x_0, N_max)
res_2, point_2 = Newton(f_2, df_2, x_0, N_max)
plt.plot(N, res_1, label="Метод сошелся к корню: {0}".format(point_1))
plt.plot(N, res_2, label="Метод сошелся к корню: {0}".format(point_2))
plt.axhline(y=x_0, color="red", linestyle=":")
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.xlabel("N - количество итераций")
plt.ylabel("Скорость сходимсоти корня")
plt.legend()

plt.grid()
plt.show()
