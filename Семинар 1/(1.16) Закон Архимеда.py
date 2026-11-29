import matplotlib.pyplot as plt
import numpy as np

N_max = 100
h_0 = 1
R = 2


def f(h):
    return h**2 * (3 * R - h) - 2.4 * R**3


def df(h):
    return 6 * R * h - 3 * h**2


def Newton(f, df, x_0, N_max):
    x = np.zeros(N_max)
    x[0] = x_0

    for i in range(1, N_max):
        if abs(df(x[i - 1])) < 1e-16:
            return x, x[i - 1]
        else:
            x[i] = x[i - 1] - (f(x[i - 1]) / df(x[i - 1]))
    return x, x[N_max - 1]


res = Newton(f, df, h_0, N_max)
N = np.arange(1, N_max + 1)
res_1, point_1 = Newton(f, df, h_0, N_max)

plt.plot(N, res_1, label="Метод сошелся к корню: {0}".format(point_1))

plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.xlabel("N - количество итераций")
plt.ylabel("Скорость сходимсоти корня")
plt.legend()

plt.grid()
plt.show()


print(res)
