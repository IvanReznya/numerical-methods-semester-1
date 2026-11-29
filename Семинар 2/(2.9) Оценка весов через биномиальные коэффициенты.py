import math

import matplotlib.pyplot as plt
import numpy as np

n = 50  # Уменьшим для наглядности

# Создаем РАВНООТСТОЯЩИЕ узлы на [0,1] (как для биномиальных весов)
x = np.linspace(-1, 1, n)


def weight_barycentric(nodes):
    """Вычисляет барицентрические веса через произведение разностей"""
    operations = 0
    w = np.ones(len(nodes))
    for i in range(len(nodes)):
        for j in range(len(nodes)):
            if i != j:
                w[i] *= 1 / (nodes[i] - nodes[j])
                operations += 1
    return w


# Вычисляем оба типа весов
w_barycentric = weight_barycentric(x)
w_binomial = np.array(
    [(-1) ** (i) * math.comb(n - 1, i) for i in range(n)]
)  # Обратите внимание: n-1!

# Нормируем для сравнения (делаем максимальный вес равным 1)
w_barycentric_norm = w_barycentric / np.max(np.abs(w_barycentric))
w_binomial_norm = w_binomial / np.max(np.abs(w_binomial))

print("Биномиальные веса:", w_binomial)
print("Барицентрические веса:", w_barycentric)
print("Нормированные биномиальные:", w_binomial_norm)
print("Нормированные барицентрические:", w_barycentric_norm)

# Визуализация
N = np.arange(0, n, 1)
plt.figure(figsize=(12, 6))

plt.subplot(1, 2, 1)
plt.plot(N, w_binomial, "bo-", label="Биномиальные веса")
plt.plot(N, w_barycentric, "ro-", label="Барицентрические веса")
plt.title("Абсолютные значения")
plt.grid()
plt.legend()

plt.subplot(1, 2, 2)
plt.plot(N, w_binomial_norm, "bo-", label="Нормированные биномиальные")
plt.plot(N, w_barycentric_norm, "ro--", label="Нормированные барицентрические")
plt.title("Нормированные значения")
plt.grid()
plt.legend()

plt.tight_layout()
plt.show()

# Проверка пропорциональности
print(f"\nКоэффициент пропорциональности: {w_barycentric[0] / w_binomial[0]}")
print("Отношения w_barycentric/w_binomial:")
for i in range(n):
    ratio = w_barycentric[i] / w_binomial[i]
    print(f"i={i}: {ratio}")
