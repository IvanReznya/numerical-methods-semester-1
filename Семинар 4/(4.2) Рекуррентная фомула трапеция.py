import numpy as np


def f_1(x):
    return 1 / (x + 4)


def f_2(x):
    return np.exp(2 * x)


def recurrent_trap(f, a, b, eps):
    h_prev = b - a
    h_next = (b - a) / 2
    T_prev = h_prev / 2 * (f(a) + f(b))
    T_next = h_prev / 4 * (f(a) + f(b)) + h_next * f(a + h_next)
    k = 2  # Число интервалов
    N = k + 1  # Число точек
    while abs(T_next - T_prev) > eps:
        k += 1
        h_next = (b - a) / (2 ** (k - 1))
        T_prev = T_next
        res = 0
        for i in range(1, 2 ** (k - 2) + 1):
            res += f(a + (2 * i - 1) * h_next)
        T_next = 0.5 * T_prev + h_next * res
        N = k + 1
    return T_next, k, N


res_1, k_1, N_1 = recurrent_trap(f_1, 0, 2, 1e-4)
print(
    f"Найденное значение: {res_1}\nКоличество инетрвалов: {k_1}\nКоличество точек разбиения: {N_1}\n"
)

res_2, k_2, N_2 = recurrent_trap(f_2, 0.2, 1.1, 1e-4)
print(
    f"Найденное значение: {res_2}\nКоличество инетрвалов: {k_2}\nКоличество точек разбиения: {N_2}\n"
)
