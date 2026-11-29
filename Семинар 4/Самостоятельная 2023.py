import numpy as np
from scipy.integrate import quad

a, b = -0.5, 1
x1 = np.linspace(0.5, 2, 4)
x2 = np.linspace(0.5, 2, 7)


def f_1(x):
    return np.cos(3 * x) * np.exp(-2 * x)


def f_2(x):
    return (1 - np.cos(x)) * np.exp(3 * x)


def Trapecia(f, x):
    h = [x[i] - x[i - 1] for i in range(1, len(x))]
    res = 0
    for i in range(len(x) - 1):
        res += 0.5 * h[i] * (f(x[i]) + f(x[i + 1]))
    return res


I, error = quad(f_1, 0.5, 2, epsabs=1e-16)

error1 = abs(Trapecia(f_1, x1) - I)
error2 = abs(Trapecia(f_1, x2) - I)

print(I)
print(Trapecia(f_1, x1))
print(Trapecia(f_1, x2))
print(error2 / error1)
print()


def Simson(f, a, b, N):
    h = (b - a) / N
    x = np.linspace(a, b, N + 1)
    y1 = f(x)
    y2 = np.zeros(len(x))
    y2[1:-1] = f(x[1:-1])
    y3 = np.zeros(len(x))
    y3[1:-1:2] = 2 * f(x[1:-1:2])
    S = np.sum(y1 + y2 + y3) * h / 3
    return S


I_1, error = quad(f_2, a, b, epsabs=1e-16)

error1 = abs(Simson(f_2, a, b, 2) - I_1)
error2 = abs(Simson(f_2, a, b, 4) - I_1)

print(I_1)
print(Simson(f_2, a, b, 2))
print(Simson(f_2, a, b, 4))
print(error1 / error2)
