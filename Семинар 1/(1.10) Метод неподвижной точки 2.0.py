import matplotlib.pyplot as plt
import numpy as np

m = np.arange(0.00001, 4 + 0.1, 0.1)
N = 100
x_0 = -1


def f(x, m):
    return m * x * (1 - x)


X = np.arange(-10, 10, 0.01)
for i in m:
    plt.plot(X, f(X, i))


def phi_2(x_0):
    phi_val = np.zeros(N + 1)
    phi_val[0] = x_0
    for i in range(0, N - 1):
        phi_val[i + 1] = phi_val[i] / (2 - phi_val[i])
    return phi_val[N - 1]


res_1 = phi_2(x_0)
res_2 = phi_2(-x_0)
plt.ylim(-5, 2)
plt.xlim(-2, 2)
plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.axvline(x=res_1, color="red", linestyle=":")
plt.axvline(x=res_2, color="red", linestyle=":")
plt.grid()

plt.show()
