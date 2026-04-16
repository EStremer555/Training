import random
import math

def f(x):
    return 1 / math.sqrt(2*x*x + 0.3)

a = 0.8
b = 1.7
n = 1000

def left_rect():
    h = (b - a) / n
    s = 0
    for i in range(n):
        s += f(a + i*h)
    return h * s

def right_rect():
    h = (b - a) / n
    s = 0
    for i in range(1, n+1):
        s += f(a + i*h)
    return h * s

def mid_rect():
    h = (b - a) / n
    s = 0
    for i in range(n):
        s += f(a + (i + 0.5)*h)
    return h * s

def trapezoid():
    h = (b - a) / n
    s = (f(a) + f(b)) / 2
    for i in range(1, n):
        s += f(a + i*h)
    return h * s

def simpson():
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        if i % 2 == 0:
            s += 2 * f(a + i*h)
        else:
            s += 4 * f(a + i*h)
    return h * s / 3

def monte_carlo():
    s = 0
    for _ in range(n):
        x = random.uniform(a, b)
        s += f(x)
    return (b - a) * s / n

def double_calc(method):
    global n
    n1 = n
    n2 = 2 * n
    n = n1
    I1 = method()
    n = n2
    I2 = method()
    n = n1
    return I2 + (I2 - I1) / 3

print("Left:", left_rect())
print("Right:", right_rect())
print("Mid:", mid_rect())
print("Trapezoid:", trapezoid())
print("Simpson:", simpson())
print("Monte Carlo:", monte_carlo())
print("Refined (Simpson):", double_calc(simpson))
