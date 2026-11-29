a = 0
b = 1
eps = 10**-3


def f(x):
    return 4 / (1 + x**2)


def Trap(f, a, b, N):
    h = (b - a) / N
    res = f(a) + f(b)
    for i in range(1, N):
        res += 2 * f(a + i * h)
    return res * h / 2


def Adaptive_Trap(f, a, b, eps):
    T0 = Trap(f, a, b, 1)
    T1 = Trap(f, a, b, 2)
    if abs((T0 - T1) / 3) < eps:
        return T1 + (T0 - T1) / 3
    c = (a + b) / 2
    s1 = Adaptive_Trap(f, a, c, eps / 2)
    s2 = Adaptive_Trap(f, c, b, eps / 2)
    return s1 + s2


print(Adaptive_Trap(f, a, b, eps))
print(Trap(f, a, b, 5))
