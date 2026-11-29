import matplotlib.pyplot as plt
import numpy as np

m0_true = 9
H = 0.19
H0 = 0.011

T = np.array([0.49, 0.588, 0.683, 0.774, 0.859, 0.896, 1.01, 1.08, 1.18])
S_T = np.array([0.042, 0.047, 0.051, 0.053, 0.057, 0.058, 0.06, 0.06, 0.07])


m = np.arange(len(T))

T2 = T
w = 1 / (S_T**2)

A = np.array([[np.sum(m**2 * w), np.sum(m * w)], [np.sum(m * w), np.sum(w)]])


b = np.array([np.sum(T2 * m * w), np.sum(T2 * w)])

a, b = np.linalg.solve(A, b)
delta = np.sum(m**2 * w) * np.sum(w) - np.sum(m * w) ** 2

g = (4 * np.pi**2 * H) / (a * m0_true)
S_a = np.sqrt(np.sum(w) / delta)
S_b = np.sqrt(np.sum(w * m**2) / delta)
S_g = g * np.sqrt((S_a / a) ** 2 + (0.001 / H) ** 2)
l0 = b * g / (4 * np.pi**2)
center_of_mass = H0 - l0

print(f"g = {g:.3f} ± {S_g} м/с²")
print(f"a = {a} ± {S_a}")
print(f"a = {b} ± {S_b}")
print(f"l0 = {b * g / (4 * np.pi**2)}")

plt.plot(m, a * m + b)
plt.errorbar(m, T2, yerr=S_T, fmt="o", capsize=4)
plt.grid()
plt.savefig("Физпрак", dpi=300)
plt.show()
