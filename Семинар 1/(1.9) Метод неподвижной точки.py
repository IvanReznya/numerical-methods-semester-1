import math

import matplotlib.pyplot as plt
import numpy as np

N = 100
x_0 = 4


def f(x):
    return x**2 - 2 * x - 3


X = np.arange(-10, 10, 0.001)


def phi_1(x_0):
    phi_val = x_0
    for i in range(0, N):
        phi_val = math.sqrt(2 * phi_val + 3)
    return phi_val


def phi_2(x_0):
    phi_val = np.zeros(N + 1)
    phi_val[0] = x_0
    for i in range(0, N - 1):
        phi_val[i + 1] = 3 / (phi_val[i] - 2)
    return phi_val[N - 1]


def phi_3(x_0):
    phi_val = np.zeros(N)
    n = 1
    phi_val[0] = x_0
    for i in range(0, N - 1):
        phi_val[i + 1] = (phi_val[i] ** 2 - 3) / 2
    return phi_val[N - 1]


res_1 = phi_1(x_0)
res_2 = phi_2(x_0)
res_3 = phi_3(x_0)

plt.plot(X, f(X))
plt.axvline(
    x=res_1, linestyle="-.", color="yellow", label="Корень метода 1 = {0}".format(res_1)
)
plt.axvline(
    x=res_2, linestyle=":", color="red", label="Корень метода 2 = {0}".format(res_2)
)
plt.axvline(
    x=res_3,
    linestyle="--",
    color="green",
    label="Корень метода 3 = {0}".format((res_3)),
)
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.ylim(-10, 10)
plt.xlim(-5, 5)
plt.grid()
plt.legend()
print("Найденный корень = ", res_2)
print("Найденный корень = ", res_3)
plt.show()
