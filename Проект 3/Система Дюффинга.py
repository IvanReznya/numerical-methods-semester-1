from math import floor

import matplotlib.pyplot as plt
import numpy as np
from scipy.fft import fft
from scipy.integrate import solve_ivp


def f(t, y):
    x1, x2 = y
    return np.array([x2, -delta * x2 - a * x1 - betta * x1**3 + gamma * np.cos(w0 * t)])


def center(Y):
    def search_peak(Y):
        Y = abs(Y)
        N = len(Y)
        index = []
        i = N // 2
        while i >= 0:
            if abs(Y[i]) > 30:
                index.insert(0, i)
            i -= 1
        return index

    index_peak = search_peak(Y)
    center = []
    for i in index_peak:
        if abs(Y[i]) - abs(Y[i + 1]) > 0:
            center.append(i)
    return center


def search_T(y, tol):

    N = len(y)
    i = 0
    dt = t[1] - t[0]
    while i < N and (abs(y[i, 0] - y[0, 0]) < tol or abs(y[i, 1] - y[0, 1]) < tol):
        i += 1

    if i == N:
        return 1

    while i < N and (abs(y[i, 0] - y[0, 0]) >= tol or abs(y[i, 1] - y[0, 1]) >= tol):
        i += 1

    if i == N:
        return None

    return i * dt


def T_c(T, x1):
    dt = t[1] - t[0]
    T = floor(T / dt)
    i = 0
    atol = np.zeros(len(x1))
    while i + T < len(x1):
        atol[i] = abs(x1[i] - x1[i + T])
        i += 1
    return np.mean(atol)


a = -1
betta = 1
delta = 0.3
w0 = 1.2
x0 = [0.4, 0.1]

gamma = 0.28

N = 10000
t0 = 0
tend = 1000
t = np.linspace(t0, tend, N, endpoint=False)
solve = solve_ivp(f, [t0, tend], x0, t_eval=t)

x1, x2 = solve.y

w = 2 * np.pi / tend * np.arange(0, N)

Y = fft(x1)
x1 = x1[2000:]
x2 = x2[2000:]
t = t[2000:]
y1 = solve.y.T
y1 = y1[2000:, :]

center = center(Y)

T_f = 2 * np.pi / w[center[1]]
T = search_T(y1, 3e-2)

atol_f = T_c(T_f, x1)
atol = T_c(T, x1)

print(
    f"Период полученный анализом спектрограммы: {T_f:.3f} на частоте w = {w[center[1]]} с погрешностью: atol = {atol_f}"
)
print(
    f"Период полученный анализом фазовой кривой: {T:.3f} с погрешностью: atol = {atol}"
)


plt.figure(1, figsize=(13, 7))


plt.plot(x1, x2)
plt.title("Фазовый портрет")
plt.xlabel("$x_1(t)$")
plt.ylabel("$x_2(t)$")
plt.grid()
plt.savefig("Фазовый портрет.pdf", dpi=300)


plt.figure(2, figsize=(13, 7))


plt.title("Спектрограмма")
plt.plot(w, abs(Y) / N)
plt.xlabel("Частоты w")
plt.ylabel("|fft(y)|/N")
plt.grid()
plt.xlim(-0.1, 5)


plt.figure(3, figsize=(13, 7))

plt.subplot(2, 2, 1)
plt.plot(x1, x2)
plt.title("Фазовый портрет")
plt.xlabel("$x_1(t)$")
plt.ylabel("$x_2(t)$")
plt.grid()

plt.subplot(2, 2, 2)
plt.title("Спектрограмма")
plt.plot(w, abs(Y) / N)
plt.grid()
plt.xlabel("Частоты w")
plt.ylabel("|fft(y)|/N")
plt.xlim(0, 5)
plt.scatter(w[center[1]], abs(Y[center[1]]) / N, color="red")
plt.scatter(w[center[1]], abs(Y[center[1]]) / N, color="red")

plt.subplot(2, 2, 3)
plt.plot(t, x1)
plt.title("Координата x1")
plt.xlabel("Время t")
plt.ylabel("$x_1(t)$")
plt.grid()
plt.scatter(t[floor(T / (t[1] - t[0]))], x1[floor(T / (t[1] - t[0]))], color="red")
plt.xlim(200, 300)


plt.subplot(2, 2, 4)
plt.title("Координата x2")
plt.xlabel("Время t")
plt.ylabel("$x_2(t)$")
plt.plot(t, x2)
plt.grid()
plt.xlim(200, 300)
plt.scatter(t[floor(T_f / (t[1] - t[0]))], x2[floor(T_f / (t[1] - t[0]))], color="red")
plt.tight_layout()


plt.show()
