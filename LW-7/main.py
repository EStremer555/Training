import numpy as np

# функції
def f1(x):
    return 1 / np.sqrt(2*x**2 + 0.3)

def f2(x):
    return np.sin(x**2 - 1) / (2*np.sqrt(x))


# ---- Методи ----

def left_rect(f, a, b, n):
    h = (b - a) / n
    x = np.linspace(a, b-h, n)
    return h * np.sum(f(x))

def right_rect(f, a, b, n):
    h = (b - a) / n
    x = np.linspace(a+h, b, n)
    return h * np.sum(f(x))

def mid_rect(f, a, b, n):
    h = (b - a) / n
    x = np.linspace(a + h/2, b - h/2, n)
    return h * np.sum(f(x))

def trapezoid(f, a, b, n):
    h = (b - a) / n
    x = np.linspace(a, b, n+1)
    return h * (np.sum(f(x)) - (f(a)+f(b))/2)

def simpson(f, a, b, n):
    if n % 2 == 1:
        n += 1
    h = (b - a) / n
    x = np.linspace(a, b, n+1)
    return h/3 * (f(a) + f(b) +
                  4*np.sum(f(x[1:-1:2])) +
                  2*np.sum(f(x[2:-2:2])))

def monte_carlo(f, a, b, n):
    x = np.random.uniform(a, b, n)
    return (b - a) * np.mean(f(x))


# ---- Подвійний перерахунок ----
def runge(method, f, a, b, n, p):
    I1 = method(f, a, b, n)
    I2 = method(f, a, b, 2*n)
    return I2 + (I2 - I1)/(2**p - 1)


# ---- Обчислення ----

a1, b1 = 0.8, 1.7
a2, b2 = 1.3, 2.1
n = 1000

methods = [
    ("Left", left_rect, 1),
    ("Right", right_rect, 1),
    ("Mid", mid_rect, 2),
    ("Trapezoid", trapezoid, 2),
    ("Simpson", simpson, 4),
]

print("Інтеграл 1:")
for name, m, p in methods:
    val = m(f1, a1, b1, n)
    runge_val = runge(m, f1, a1, b1, n, p)
    print(f"{name}: {val:.6f}, Runge: {runge_val:.6f}")

print("Monte Carlo:", monte_carlo(f1, a1, b1, n))


print("\nІнтеграл 2:")
for name, m, p in methods:
    val = m(f2, a2, b2, n)
    runge_val = runge(m, f2, a2, b2, n, p)
    print(f"{name}: {val:.6f}, Runge: {runge_val:.6f}")

print("Monte Carlo:", monte_carlo(f2, a2, b2, n))