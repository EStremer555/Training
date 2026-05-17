import numpy as np
import matplotlib.pyplot as plt

x1 = np.linspace(-5, 50, 400)

def get_x2(x1):
    return (47 - x1) / 2


plt.figure(figsize=(8,6))


plt.plot(x1, get_x2(x1), label="x1 + 2x2 = 47")


plt.axvline(0, color="green", label="x1 >= 0")
plt.axhline(0, color="red", label="x2 >= 0")

plt.axvline(10, color="purple", label="x1 <= 10")
plt.axhline(15, color="lime", label="x2 <= 15")


points = [(0,0), (10,0), (10,15), (0,15)]

max_profit = -1
best_point = None

for x_1, x_2 in points:

    F = 40 * x_1 + 70 * x_2

    if F > max_profit:
        max_profit = F
        best_point = (x_1, x_2)


X = [p[0] for p in points]
Y = [p[1] for p in points]


plt.fill(X, Y, color="lightblue", alpha=0.5)

opt_x, opt_y = best_point

for x, y in points:
    plt.plot(x, y, "ko")
    plt.text(x + 0.5, y + 0.5, f"({x},{y})")

plt.plot(opt_x, opt_y, "ro", markersize=10)

plt.text(opt_x + 1, opt_y - 2, f"Оптимальний заробіток {max_profit} грн", color="red")

plt.xlim(-5, 50)
plt.ylim(-5, 50)

plt.xlabel("x1")
plt.ylabel("x2")

plt.grid(True)
plt.legend()

plt.show()
