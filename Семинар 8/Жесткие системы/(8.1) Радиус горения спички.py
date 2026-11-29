import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp


def f(t, y):
    return y**2 - y**3


delta = 1e-2
t0 = 0
tend = 2 / delta
y0 = [delta]

methods = ["RK23", "RK45", "DOP853", "BDF", "Radau", "LSODA"]

for method in methods:
    solve = solve_ivp(f, [t0, tend], y0, method=method)
    plt.plot(solve.t, solve.y[0, :], label=f"{method}, N = {solve.nfev}")

plt.legend()
plt.grid()
plt.show()
