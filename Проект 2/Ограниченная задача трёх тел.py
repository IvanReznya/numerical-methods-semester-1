import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp

m1 = 5.9722e24
m2 = 7.35e22
R = 384400 * 1000
r1 = m2 * R / (m1 + m2)
r2 = m1 * R / (m1 + m2)
T = 27.3 * 24 * 3600
omega = 2 * np.pi / T
G = 6.67e-11
mu = 1

dv_earth = 0
r_earth = 1e7

dv_moon = 30000
r_moon = 2.2e7

v0_earth = (np.sqrt(G * m1 / r_earth)) + dv_earth
v0_moon = (np.sqrt(G * m2 / r_moon)) + dv_moon


y0 = [r_earth - r1, 0, 0, mu * (r_earth - r1) * v0_earth]


print("Земля:")
print(
    f"Радиус орбиты r = {r_earth};\nПервая космическая скорость для данного радиуса = {(np.sqrt(G * m1 / r_earth))} м/с;\nВторая космическая скорость для данного радиуса = {(np.sqrt(2 * G * m1 / r_earth))} м/с"
)
print("Луна")
print(
    f"Радиус орбиты r = {r_moon};\nПервая космическая скорость для данного радиуса = {(np.sqrt(G * m2 / r_moon))} м/с;\nВторая космическая скорость для данного радиуса = {(np.sqrt(2 * G * m2 / r_moon))} м/с"
)


def phi1(t):
    return omega * t + np.pi


def phi2(t):
    return omega * t


def f(t, y):
    r, phi, p_r, p_phi = y
    s1 = np.sqrt(r1**2 + r**2 - 2 * r * r1 * np.cos(phi - phi1(t)))
    s2 = np.sqrt(r2**2 + r**2 - 2 * r * r2 * np.cos(phi - phi2(t)))

    dr_dt = p_r / mu
    dphi_dt = p_phi / (mu * r**2)
    dpr_dt = (
        p_phi**2 / (mu * r**3)
        - G * m1 * mu / s1**3 * (r - r1 * np.cos(phi - phi1(t)))
        - G * m2 * mu / s2**3 * (r - r2 * np.cos(phi - phi2(t)))
    )
    dpphi_dt = -G * m1 * mu / (s1**3) * r * r1 * np.sin(phi - phi1(t)) - G * m2 * mu / (
        s2**3
    ) * r * r2 * np.sin(phi - phi2(t))
    return np.array([dr_dt, dphi_dt, dpr_dt, dpphi_dt])


solve = solve_ivp(f, [0, T / 20], y0, method="LSODA", rtol=1e-9, atol=1e-10)
time = solve.t
r, phi, p_r, p_phi = solve.y

x = r * np.cos(phi)
y = r * np.sin(phi)

x_earth = np.zeros(len(time))
y_earth = np.zeros(len(time))
s1 = np.zeros([len(time), 2])

for i in range(len(time)):
    t = time[i]
    s1[i] = [
        r[i] * np.cos(phi[i]) - r1 * np.cos(phi1(t)),
        r[i] * np.sin(phi[i]) - r1 * np.sin(phi1(t)),
    ]
    A = np.array(
        [[np.cos(phi2(t)), np.sin(phi2(t))], [-np.sin(phi2(t)), np.cos(phi2(t))]]
    )

    x_earth[i], y_earth[i] = A @ s1[i]


x_moon = np.zeros(len(time))
y_moon = np.zeros(len(time))
s2 = np.zeros([len(time), 2])

for i in range(len(time)):
    t = time[i]
    s2[i] = [
        r[i] * np.cos(phi[i]) - r2 * np.cos(phi2(t)),
        r[i] * np.sin(phi[i]) - r2 * np.sin(phi2(t)),
    ]
    A = np.array(
        [[np.cos(phi1(t)), np.sin(phi1(t))], [-np.sin(phi1(t)), np.cos(phi1(t))]]
    )

    x_moon[i], y_moon[i] = A @ s2[i]


psi = np.linspace(0, 2 * np.pi, 1000)

Earth_x = r2 * np.cos(psi)
Earth_y = r2 * np.sin(psi)

Moon_x = r2 * np.cos(psi)
Moon_y = r2 * np.sin(psi)

s1 = np.sqrt(r**2 + r1**2 - 2 * r1 * r * np.cos(phi - phi1(time)))
s2 = np.sqrt(r**2 + r2**2 - 2 * r2 * r * np.cos(phi - phi2(time)))
E = p_r**2 / (2 * mu) + p_phi**2 / (2 * mu * r**2) - G * mu * m1 / s1 - G * mu * m2 / s2


plt.figure(figsize=(15, 8))
plt.subplot(2, 2, 1)
plt.plot(x_earth, y_earth)
plt.plot(Earth_x, Earth_y, ls="--", color="grey")
plt.scatter(R, [0], color="grey", label="Moon")
plt.scatter([0], [0], color="blue", label="Earth")
plt.legend()
plt.title("Траектория орбиты (В системе Земля)")
plt.axis("equal")
plt.grid()

plt.subplot(2, 2, 2)
plt.plot(time, E)
plt.ylabel("E(t)")
plt.grid()

plt.subplot(2, 2, 3)
plt.plot(x_moon, y_moon)
plt.scatter([0], [0], color="grey", label="Moon")
plt.scatter(R, [0], color="blue", label="Earth")
plt.legend()
plt.axis("equal")
plt.title("Траектория орбиты (В системе Луна)")
plt.grid()

plt.subplot(2, 2, 4)
plt.plot(x, y)
plt.axis("equal")
plt.grid()
plt.scatter(-r1, 0, label="Earth")
plt.scatter(r2, 0, label="Moon", color="grey")
plt.title("Траектория орбиты (В системе центра масс)")
plt.plot(Earth_x, Earth_y, ls="--", color="grey")
plt.legend()


# plt.savefig('График', dpi=300)
plt.tight_layout()

plt.show()
