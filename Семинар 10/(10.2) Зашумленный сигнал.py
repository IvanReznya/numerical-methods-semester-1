import matplotlib.pyplot as plt
import numpy as np
from scipy.fft import fft, ifft

N = 1500
f = 1000
T = N / f

t = np.linspace(0, T, N, endpoint=False)
w = 2 * np.pi / T * np.arange(0, N)
nu = w / (2 * np.pi)

s = 0.7 * np.sin(2 * np.pi * 50 * t) + np.sin(2 * np.pi * 120 * t)
y = s + np.random.normal(loc=0, scale=2, size=len(s))

S = fft(s)
Y = fft(y)


p_max = max(abs(Y))
Y_new = Y * (abs(Y) > p_max / 2)
y_new = ifft(Y_new)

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
plt.plot(nu, abs(S), label="Спектр сигнала")
plt.plot(nu, abs(Y), label="Спектр сигнала с шумом")
plt.title("Спектрограмма")
plt.xlabel("Частоты w")
plt.ylabel("|fft(y)|")
plt.xlim(0, 200)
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
plt.plot(nu, abs(S), label="Спектр сигнала")
plt.plot(nu, abs(Y_new), label="Спектр сигнала после фильтрации")
plt.title("Спектрограмма после фильтрации")
plt.xlabel("Частоты w")
plt.ylabel("|fft(y)|")
plt.xlim(0, 200)
plt.legend()
plt.grid()


plt.tight_layout()
plt.show()
