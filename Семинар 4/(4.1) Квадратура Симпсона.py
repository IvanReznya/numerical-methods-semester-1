import matplotlib.pyplot as plt
import numpy as np

n = 6


def f(x):
    return 4 / (1 + x**2)


def trap(f, a, b, N):
    h = (b - a) / N
    res = f(a) + f(b)
    for i in range(1, N):
        res += 2 * f(a + i * h)
    return res * h / 2


def Simpson(f, a, b, N):  # N - Число отрезков разбиения
    arr = np.linspace(a, b, N + 1)
    h = (b - a) / N
    y1 = f(arr)
    y2 = np.zeros(len(arr))
    y2[1:-1] = f(arr[1:-1])
    y3 = np.zeros(len(arr))
    y3[1:-1:2] = 2 * f(arr[1:-1:2])
    S = np.sum(y1 + y2 + y3) * h / 3
    return S


def Romberg_fith_trap(f, a, b, n):
    R = np.zeros((n, n))
    for i in range(n):
        R[i, 0] = trap(f, a, b, 2 ** (i + 1))
    for k in range(0, n):
        for j in range(1, k + 1):
            R[k, j] = R[k, j - 1] + 1 / (4**j - 1) * (R[k, j - 1] - R[k - 1, j - 1])
    return R


def Romberg_fith_Simpson(f, a, b, n):
    R = np.zeros((n, n))
    for i in range(n):
        R[i, 0] = Simpson(f, a, b, 2 * 2**i)
    for k in range(0, n):
        for j in range(1, k + 1):
            R[k, j] = R[k, j - 1] + 1 / (4**j - 1) * (R[k, j - 1] - R[k - 1, j - 1])
    return R


def pramoug(f, a, b, N):
    h = (b - a) / N
    res = 0
    for i in range(0, N - 1):
        res += h * f(a + i * h)
    return res


N_plot = np.arange(1, 10, 1)
rtol = np.array(
    [
        np.abs(np.pi - trap(f, 0, 1, 2 * i)) / np.abs(np.pi - trap(f, 0, 1, i))
        for i in N_plot
    ]
)

print(trap(f, 0, 1, 5))
print(Simpson(f, 0, 1, 100))
print(pramoug(f, 0, 1, 100))

plt.plot(N_plot, rtol)
plt.axhline(y=1 / 4, color="red", ls="--")
plt.show()
