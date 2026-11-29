import matplotlib.pyplot as plt
import numpy as np

a = 1
b = 2
N = 100
x = np.linspace(a, b, N)
w = np.zeros(N)


def f(n):
    return n**2


def weight_darycentric(n):
    operations = 0
    for i in range(n):
        for j in range(n):
            if i != j:
                w[i] *= 1 / (x[i] - x[j])
                operations += 1
    return operations


res_operation = [weight_darycentric(i) for i in range(0, N, 1)]
n = np.arange(0, N, 1)
plt.plot(n, res_operation, label="Полученные результаты")
plt.plot(n, f(n), linestyle=":", label="График $n^2$")
plt.xlabel("n")
plt.ylabel("Количество опеераций")
plt.legend()
plt.grid()
plt.show()
