import matplotlib.pyplot as plt
import numpy as np


def P(x):
    return (
        924 * x**6 - 2772 * x**5 + 3150 * x**4 - 1680 * x**3 + 420 * x**2 - 42 * x + 1
    )


def Bisection(f, a, b):
    x = np.zeros(3)
    x[0] = a
    x[1] = b
    while abs(x[1] - x[0]) > 1e-10:
        x[2] = (x[0] + x[1]) / 2
        if f(x[0]) * f(x[2]) < 0:
            x[1] = x[2]
        else:
            x[0] = x[2]
    return x[2]


x_scan = np.linspace(0, 1, 100)
roots_intervals = []
for i in range(len(x_scan) - 1):
    if P(x_scan[i]) * P(x_scan[i + 1]) < 0:
        roots_intervals.append((x_scan[i], x_scan[i + 1]))

roots = []
for a, b in roots_intervals:
    root = Bisection(P, a, b)
    roots.append(root)
roots = sorted(roots)
print(roots)


x_plot = np.linspace(0, 1, 1000)
plt.plot(x_plot, P(x_plot))
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.scatter(roots, P(np.array(roots)))
plt.grid()
plt.show()
