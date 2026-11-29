import matplotlib.pyplot as plt
import numpy as np

a = 0
b = np.pi
N = 20


def K(t, s):
    return np.cos(t - s)


def f(t):
    return (1 - np.pi / 2) * np.sin(t)


def analytic(t):
    return np.sin(t)


def Integration_equation(K, f, a, b, N):

    nodes = np.linspace(a, b, N + 1)
    h = (b - a) / N
    weight = np.ones(N + 1) * h / 3
    weight[1:-1:2] = 4 * h / 3
    weight[2:-1:2] = 2 * h / 3
    K_mat = np.zeros((N, N))
    F_mat = np.zeros(N)
    E = np.identity(N)

    for i in range(N):
        for j in range(N):
            K_mat[i, j] = weight[j] * K(nodes[i], nodes[j])
    for i in range(N):
        F_mat[i] = f(nodes[i])
    x = np.linalg.solve(E - K_mat, F_mat)
    t_plot = np.linspace(a, b, 100)
    x_num = []
    for t in t_plot:
        res = 0
        for j in range(N):
            res += weight[j] * K(t, nodes[j]) * x[j]
        res += f(t)
        x_num.append(res)

    return t_plot, x_num


t_plot = np.linspace(a, b, 100)
t, x = Integration_equation(K, f, a, b, N)
plt.plot(t, x, lw=3, linestyle="--")
plt.plot(t_plot, analytic(t_plot))
plt.grid()
plt.show()
