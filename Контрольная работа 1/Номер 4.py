import matplotlib.pyplot as plt
import numpy as np


def fixed_point_method(c, x0, tolerance=1e-6, max_iterations=1000):
    x = x0
    for i in range(max_iterations):
        x_new = c * x * (1 - x)  # Правая часть уравнения
        if abs(x_new - x) < tolerance:
            return x_new
        x = x_new
    return x


# Параметры
c_min = 0
c_max = 3
step = 0.01
c_values = np.arange(c_min, c_max + step, step)

# Массивы для хранения решений
x_solutions = []

# Метод продолжения по параметру
x_prev = 0.1  # Начальное приближение для первого значения c

for c in c_values:
    if c == 0:
        # При c=0 уравнение имеет только тривиальное решение x=0
        x_solution = 0.0
    else:
        # Используем предыдущее решение как начальное приближение
        x_solution = fixed_point_method(c, x_prev)

    x_solutions.append(x_solution)
    x_prev = x_solution  # Сохраняем для следующей итерации

# Построение графика
plt.figure(figsize=(12, 8))
plt.plot(c_values, x_solutions, "b-", linewidth=1, label="Решение x(c)")
plt.xlabel("c", fontsize=12)
plt.ylabel("x", fontsize=12)
plt.title("Решение уравнения x = c·x·(1-x) методом неподвижной точки", fontsize=14)
plt.grid(True, alpha=0.3)
plt.xlim(c_min, c_max)
plt.ylim(-0.1, 1.1)

# Добавляем аналитические решения для сравнения
c_analytical = np.linspace(1, 3, 100)
x_analytical1 = np.zeros_like(c_analytical)  # Тривиальное решение
x_analytical2 = 1 - 1 / c_analytical  # Нетривиальное решение

plt.plot(c_analytical, x_analytical1, "r--", alpha=0.7, label="Тривиальное решение x=0")
plt.plot(
    c_analytical, x_analytical2, "g--", alpha=0.7, label="Нетривиальное решение x=1-1/c"
)
plt.legend()

plt.tight_layout()
plt.show()
