import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


def f(t, y):
    return -y - 5 * np.exp(-t) * np.sin(5 * t)


t0 = 0
tend = 4
y0 = [1]

methods = ["RK23", "RK45", "DOP853", "BDF", "Radau", "LSODA"]
for method in methods:
    solve = solve_ivp(f, [t0, tend], y0, method=method)
    plt.plot(solve.t, solve.y[0, :], label=f"{method}, N = {solve.nfev}")

plt.grid()
plt.legend()
plt.show()
