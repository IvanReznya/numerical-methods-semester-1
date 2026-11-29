import matplotlib.pyplot as plt
import numpy as np
from numpy.polynomial.legendre import leggauss

N = 50


def f(x, b, xm):
    if abs(abs(x) ** b - abs(xm) ** b) < 1e-12:
        return 0
    return np.sqrt(8) * 1 / np.sqrt(abs(abs(x) ** b - abs(xm) ** b))


def Gauss_leg(f, b, xm, N):
    nodes, weight = leggauss(N)
    nodes_correct = [xm * 0.5 + xm * 0.5 * nodes[i] for i in range(len(nodes))]
    res = 0
    for i in range(N):
        res += f(nodes_correct[i], b, xm) * weight[i]
    return xm * 0.5 * res


X = np.linspace(0.1, 4, 100)
B = np.linspace(0.1, 4, 100)
X_grid, B_grid = np.meshgrid(X, B)

Plot = np.zeros_like(X_grid)
for i in range(len(B)):
    for j in range(len(X)):
        Plot[i, j] = Gauss_leg(f, B_grid[i, j], X_grid[i, j], N)


contour = plt.contour(X_grid, B_grid, Plot, levels=30)
plt.colorbar(contour)
plt.clabel(contour, inline=True, fontsize=8)

plt.grid(True, alpha=0.3)
plt.show()
