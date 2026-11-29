import warnings

import matplotlib.pyplot as plt
import numpy as np

warnings.filterwarnings("ignore")


# Исходная функция
def f(x):
    return np.cos(0.5 * x - 1)


# Узлы интерполяции
x_nodes = np.array([0, 0.3, 0.6, 1.0])
y_nodes = f(x_nodes)


# 1. Построение интерполяционного полинома через систему уравнений
def lagrange_int(x_nodes, y_nodes, x):
    """
    Решение системы уравнений для коэффициентов полинома
    p(x) = a0 + a1*x + a2*x^2 + a3*x^3
    """
    n = len(x_nodes)
    # Создаем матрицу Вандермонда
    W = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            W[i, j] = x_nodes[i] ** j

    # Решаем систему A * coefficients = y_nodes
    coefficients = np.linalg.solve(W, y_nodes)

    result = 0
    for i, coeff in enumerate(coefficients):
        result += coeff * (x**i)
    return result


x_plot = np.linspace(0, 1, 100)

# plt.scatter(x_nodes, f(x_nodes), color = 'red')
poly = [lagrange_int(x_nodes, f(x_nodes), x) for x in x_plot]
error = abs(poly - f(x_plot))
print((error))
plt.plot(x_plot, poly)
plt.plot(x_plot, error)
plt.grid()
plt.show()
