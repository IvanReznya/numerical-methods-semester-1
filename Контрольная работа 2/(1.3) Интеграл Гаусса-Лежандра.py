from numpy.polynomial.legendre import leggauss

a = -3
b = 3
N = 6


def f(x):
    return 11 * x**10 + 5 * x**4 - 2


def Gauss_L(f, a, b, N):
    nodes, weight = leggauss(N)
    nodes_correct = [
        (a + b) * 0.5 + (b - a) * 0.5 * nodes[i] for i in range(len(nodes))
    ]
    res = 0
    for i in range(N):
        res += f(nodes_correct[i]) * weight[i]
    return (b - a) * 0.5 * res


print(Gauss_L(f, a, b, N))
