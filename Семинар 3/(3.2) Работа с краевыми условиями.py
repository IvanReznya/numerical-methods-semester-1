import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import CubicSpline

x = [0, 1, 2, 3]
y = [0, 0.5, 2, 1.5]
x_for_print = np.linspace(0, 3, 100)
x_for_extropolate = np.linspace(-0.5, 3.5, 100)

spline = CubicSpline(x, y)
spline_a = CubicSpline(x, y, bc_type=((1, 0.2), (1, -1)))
spline_b = CubicSpline(x, y, bc_type=((2, 0), (2, 0)))
spline_c = CubicSpline(x, y, bc_type="not-a-knot")
spline_d = CubicSpline(x, y, bc_type="natural")
spline_e = CubicSpline(x, y, bc_type=((2, -0.5), (2, 0.5)))


plt.scatter(x, y, color="red")
plt.plot(x_for_print, spline(x_for_print), label="Без краевых условий")
plt.plot(x_for_print, spline_a(x_for_print), label="Смыкающийся сплайн", linestyle="-.")
plt.plot(
    x_for_print,
    spline_b(x_for_print),
    label="Естественные краевые условия",
    linestyle="--",
)
plt.plot(x_for_print, spline_c(x_for_print), label="Экстраполяционный сплайн")
plt.plot(x_for_print, spline_d(x_for_print), label="Оканчивающийся параболами")
plt.plot(
    x_for_print,
    spline_e(x_for_print),
    label="Заданная кривизна на концах",
    linestyle="--",
)


plt.axvline(x=0, color="black")
plt.axhline(y=0, color="black")
plt.ylim(-1, 3)
plt.legend()
plt.grid()
plt.show()
