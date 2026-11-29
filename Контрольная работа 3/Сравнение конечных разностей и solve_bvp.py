import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_bvp


def f(x, y):
    # y - это массив формы (2, n), где y[0] = y(x), y[1] = dy/dx
    return np.array(
        [y[1], -3 * np.log(1 + x) * y[1] + 2 * y[0] * np.sin(x) ** 2 + 2 * x - 3]
    )


def bc(ya, yb):
    return np.array([ya[0] - 2, yb[0] - 1])


h = 1 / 3
t0, tn = 0, 1
A, B = [2], [1]
t = np.arange(t0, tn + h, h)

C = np.array(
    [
        [
            (-2 / h**2) - 2 * (np.sin(1 / 3)) ** 2,
            (1 / h**2) + 3 * np.log(4 / 3) * (1 / (2 * h)),
        ],
        [
            (1 / h**2) - 3 * np.log(5 / 3) * (1 / (2 * h)),
            (-2 / h**2) - 2 * (np.sin(2 / 3)) ** 2,
        ],
    ]
)

b = np.array(
    [
        (2 / 3) - 3 - (2 / h**2) + 3 * np.log(4 / 3) * (1 / h),
        (4 / 3) - 3 - (1 / h**2) - 3 * np.log(5 / 3) * (1 / (2 * h)),
    ]
)

y = np.linalg.solve(C, b)
yn = np.concatenate((A, y, B))

x = np.linspace(0, 1, 1000)
y = np.zeros((2, len(x)))
y[0] = 2 - x
y[1] = -1

solve = solve_bvp(f, bc, x, y)
plt.plot(t, yn)
plt.plot(x, solve.sol(x)[0])

plt.show()
