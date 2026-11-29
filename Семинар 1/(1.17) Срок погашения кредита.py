import math

N_max = 100

n_0 = 9
r_0 = 0.08
p_0 = 2

a = 10
p = 1
n = 20
r = 0.06


def for_n(x):
    return a * (1 + r) ** x - p * (((1 + r) ** x - 1) / r)


def for_r(x):
    return a * (1 + x) ** n - p * (((1 + x) ** n - 1) / x)


def for_p(x):
    return a * (1 + r) ** n - x * (((1 + r) ** n - 1) / r)


def df_n(x):
    return a * math.log(1 + r) * (1 + r) ** x - p * math.log(1 + r) * (1 + r) ** x / r


def df_r(x):
    return n * (1 + x) ** (n - 1) * (a - p / x) + p / x**2 * ((1 + x) ** n - 1)


def df_p(x):
    return -((1 + r) ** n - 1) / r


def Newton(f, df, x_0, N_max):
    x = x_0
    for i in range(0, N_max + 1):
        x = x - (f(x) / df(x))
    return x


res_1 = Newton(for_n, df_n, n_0, N_max)
res_2 = Newton(for_p, df_p, p_0, N_max)
res_3 = Newton(for_r, df_r, r_0, N_max)

print(
    f"Ответ на пункт (а): {round(res_1)}\nОтвет на пункт (б): {res_2:.2f}\nОтвет на пункт (в): {res_3:.2f}"
)
