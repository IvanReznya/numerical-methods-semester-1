import matplotlib.pyplot as plt
import numpy as np


def Spline(x_nodes, y_nodes, second_derivative_right):

    N = len(x_nodes) - 1
    h = np.array([x_nodes[i + 1] - x_nodes[i] for i in range(N)])
    d = np.array([(y_nodes[i + 1] - y_nodes[i]) / h[i] for i in range(N)])
    u = np.array([6 * (d[i] - d[i - 1]) for i in range(1, N)])
    u[N - 2] = u[N - 2] - h[N - 1] * second_derivative_right

    A = np.zeros((N - 1, N - 1))
    for i in range(N - 1):
        if i == 0:
            A[i, i] = 3 * h[0] + 2 * h[1]
            if N - 1 > 1:
                A[i, i + 1] = h[i + 1]
        elif i == N - 2:
            A[i, i - 1] = h[i]
            A[i, i] = 2 * (h[i] + h[i + 1])
        else:
            A[i, i - 1] = h[i]
            A[i, i] = 2 * (h[i] + h[i + 1])
            A[i, i + 1] = h[i + 1]

    m_inner = np.linalg.solve(A, u)
    m = np.zeros(N + 1)
    m[0] = m_inner[0]
    m[1:N] = m_inner
    m[N] = second_derivative_right

    S = np.zeros((N, 4))
    for i in range(N):
        S[i, 0] = y_nodes[i]
        S[i, 1] = d[i] - (h[i] / 6) * (2 * m[i] + m[i + 1])
        S[i, 2] = m[i] / 2
        S[i, 3] = (1 / (6 * h[i])) * (m[i + 1] - m[i])

    return S


def Parametric_spline(x_nodes, y_nodes, second_derivative_right):

    N = len(x_nodes) - 1
    s = np.array(
        [
            np.sqrt(
                (x_nodes[i] - x_nodes[i + 1]) ** 2 + (y_nodes[i] - y_nodes[i + 1]) ** 2
            )
            for i in range(N)
        ]
    )
    t = np.zeros(N + 1)
    for i in range(1, N + 1):
        t[i] = t[i - 1] + s[i - 1]

    S_1 = Spline(t, x_nodes, second_derivative_right)
    S_2 = Spline(t, y_nodes, second_derivative_right)

    return t, S_1, S_2


def Plot_parametric_spline(x_nodes, y_nodes, second_derivative_right):

    x_nodes.append(x_nodes[0])
    y_nodes.append(y_nodes[0])

    N = len(x_nodes) - 1
    t, S_1, S_2 = Parametric_spline(x_nodes, y_nodes, second_derivative_right)

    for i in range(N):
        t_segment = np.linspace(t[i], t[i + 1], 100)
        t_rel = t_segment - t[i]
        x_segment = (
            S_1[i, 0] + S_1[i, 1] * t_rel + S_1[i, 2] * t_rel**2 + S_1[i, 3] * t_rel**3
        )
        y_segment = (
            S_2[i, 0] + S_2[i, 1] * t_rel + S_2[i, 2] * t_rel**2 + S_2[i, 3] * t_rel**3
        )
        plt.plot(x_segment, y_segment, color="blue")

    plt.grid()
    plt.scatter(x_nodes, y_nodes, color="red")


x = [-1, 0, 1, 0, 1]
y = [0, 1, 0.5, 0, -1]

Plot_parametric_spline(x, y, 0)

plt.show()
