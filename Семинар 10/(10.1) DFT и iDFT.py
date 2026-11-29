import matplotlib.pyplot as plt
import numpy as np


def DFT(y):
    N = len(y)
    Y = np.zeros(N, dtype=complex)
    for n in range(N):
        for k in range(N):
            Y[n] += y[k] * np.exp(-2j * np.pi * n * k / N)
    return Y


def iDFT(Y):
    N = len(Y)
    y = np.zeros(N, dtype=complex)
    for k in range(N):
        for n in range(N):
            y[k] += 1 / N * Y[n] * np.exp(2j * np.pi * n * k / N)
    return y


N = 1500
f = 1000
T = N / f

t = np.linspace(0, T, N, endpoint=False)
w = 2 * np.pi / T * np.arange(0, N)
nu = w / (2 * np.pi)

s = np.cos(200 * t) + 0.5 * np.sin(300 * t)
y = s + np.random.normal(loc=0, scale=2, size=len(s))

S = DFT(s)
Y = DFT(y)


p_max = max(abs(Y))
Y_new = Y * (abs(Y) > p_max / 2)
y_new = iDFT(Y_new)

plt.figure(figsize=(14, 7))

plt.subplot(2, 2, 1)
plt.plot(t, s, label="Сигнал")
plt.plot(t, y, label="Сигнал с шумом")
plt.title("Сигналы")
plt.xlabel("x")
plt.ylabel("s(x), y(s)")
plt.legend()
plt.xlim(0, 0.2)
plt.grid()

plt.subplot(2, 2, 2)
plt.plot(w, abs(S), label="Спектр сигнала")
plt.plot(w, abs(Y), label="Спектр сигнала с шумом")
plt.title("Спектрограмма")
plt.xlabel("Частоты w")
plt.ylabel("|fft(y)|")
plt.xlim(0, 400)
plt.legend()
plt.grid()

plt.subplot(2, 2, 3)
plt.plot(t, s, label="Сигнал")
plt.plot(t, y_new, label="Сигнал после фильтрации")
plt.title("Результат фильтрации")
plt.xlabel("x")
plt.ylabel("s(x), y(s)")
plt.legend()
plt.xlim(0, 0.2)
plt.grid()

plt.subplot(2, 2, 4)
plt.plot(w, abs(S), label="Спектр сигнала")
plt.plot(w, abs(Y_new), label="Спектр сигнала после фильтрации")
plt.title("Спектрограмма после фильтрации")
plt.xlabel("Частоты w")
plt.ylabel("|fft(y)|")
plt.xlim(0, 400)
plt.legend()
plt.grid()


plt.tight_layout()
plt.show()
