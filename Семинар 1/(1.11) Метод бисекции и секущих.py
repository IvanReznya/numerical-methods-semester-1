import matplotlib.pyplot as plt
import numpy as np

eps = 1e-16
a = -4
b = 1


def f(x):
    return x**2 - 2 * x - 3


def metod_bisection(f, a, b, eps):
    x = np.zeros(3)
    x[0] = a
    x[1] = b
    n = 1
    N = 0
    n_max = 30
    while abs(x[n] - x[n - 1]) > eps and N < n_max:
        x[n + 1] = (x[n] + x[n - 1]) / 2
        plt.scatter(x[n + 1], 0, color="red")
        if f(x[n + 1]) * f(x[n]) > 0:
            x[n] = x[n + 1]
        else:
            x[n - 1] = x[n + 1]
        N += 1
    return np.float16(x[n + 1]), N


def metod_secant(f, a, b, eps):
    x = np.zeros(3)
    x[0] = a
    x[1] = b
    n = 1
    N = 0
    n_max = 30
    while abs(x[n] - x[n - 1]) > eps and N < n_max:
        x[n + 1] = x[n] - f(x[n]) * (x[n] - x[0]) / (f(x[n]) - f(x[0]))
        plt.scatter(x[n + 1], 0, color="green")
        x[n - 1] = x[n]
        x[n] = x[n + 1]
        N += 1
    return np.float16(x[n + 1]), N


res_1, N_1 = metod_bisection(f, a, b, eps)
res_2, N_2 = metod_secant(f, a, b, eps)
X = np.arange(-10, 10, 0.01)
plt.ylim(-5, 2)
plt.xlim(-2, 5)
plt.plot(X, f(X))
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")

plt.axvline(x=res_1, color="red", linestyle=":")
plt.scatter(
    res_1,
    0,
    color="red",
    label="Найденный корень методом биссекции: {0}, число итераций: {1}".format(
        res_1, N_1
    ),
)

plt.axvline(x=res_2, color="green", linestyle="--")
plt.scatter(
    res_2,
    0,
    color="green",
    label="Найденный корень методом хорд: {0}, число итераций: {1}".format(res_2, N_2),
)

plt.legend()
plt.grid()
plt.show()
