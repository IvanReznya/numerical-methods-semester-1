import matplotlib.pyplot as plt
import numpy as np

N_max = 100
abs_tol = 1e-9
rel_tol = 1e-9
x_0 = -100


def f(x):
    return x**2 - 2


def df(x):
    return 2 * x


def newton_method(f, df, x_0, rel_tol, abs_tol, max_iter):
    x_prev = x_0
    for n in range(max_iter):
        if abs(df(x_prev)) < abs_tol:
            raise ValueError(f"Производная равна нулю в точке x = {x_prev}")

        x_new = x_prev - f(x_prev) / df(x_prev)

        if abs(f(x_new)) < abs_tol + rel_tol * abs(x_0):
            break
        x_prev = x_new
    return x_new, n + 1


X = np.arange(-10, 10, 0.01)
root, N = newton_method(f, df, x_0, rel_tol, abs_tol, N_max)
plt.plot(X, f(X))
plt.axvline(
    x=root,
    label=f"Метод сошелся к корню: {root} за {N} итераций",
    linestyle=":",
    color="red",
)
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.grid()
plt.legend()
plt.show()
