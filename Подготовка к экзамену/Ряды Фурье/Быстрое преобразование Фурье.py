import matplotlib.animation as animation
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.grid(True)

# Создаём точку
(ball,) = ax.plot([], [], "o", markersize=20, color="blue")

x, y = 1.0, 5.0
vx, vy = 1.0, 0.5


def init():
    ball.set_data([], [])  # Пустые списки!
    return (ball,)


def update(frame):
    global x, y, vx, vy

    x += vx * 0.1
    y += vy * 0.1

    if x >= 10 or x <= 0:
        vx = -vx
    if y >= 10 or y <= 0:
        vy = -vy

    # ВАЖНО: передаём СПИСКИ, а не числа!
    ball.set_data([x], [y])
    return (ball,)


ani = animation.FuncAnimation(
    fig, update, frames=200, init_func=init, interval=50, blit=True
)

plt.show()
