import matplotlib.pyplot as plt

x = [2.4,2.6,2.8,3.0,3.2,3.4,3.6,3.8,4.0,4.2,4.4,4.6]
y = [3.526,3.782,3.945,4.043,4.104,4.155,4.222,4.331,4.507,4.775,5.159,5.683]

def divided_differences(x, y):
    n = len(x)
    coef = y[:]
    for j in range(1, n):
        for i in range(n-1, j-1, -1):
            coef[i] = (coef[i] - coef[i-1]) / (x[i] - x[i-j])
    return coef

def newton_poly(coef, x_data, x_val):
    n = len(coef)
    result = coef[n-1]
    for i in range(n-2, -1, -1):
        result = result * (x_val - x_data[i]) + coef[i]
    return result

def derivatives(coef, x_data, x0):
    h = 1e-5
    f0 = newton_poly(coef, x_data, x0)
    fp = newton_poly(coef, x_data, x0 + h)
    fm = newton_poly(coef, x_data, x0 - h)
    d1 = (fp - fm) / (2*h)
    d2 = (fp - 2*f0 + fm) / (h*h)
    return d1, d2

coef = divided_differences(x, y)

d1_vals = []
d2_vals = []

for xi in x:
    d1, d2 = derivatives(coef, x, xi)
    d1_vals.append(d1)
    d2_vals.append(d2)

plt.figure()

plt.plot(x, y, marker='o')
plt.plot(x, d1_vals, marker='o')
plt.plot(x, d2_vals, marker='o')

plt.legend(["y(x)", "f'(x)", "f''(x)"])
plt.xlabel("x")
plt.ylabel("значення")
plt.title("Функція та її похідні")
plt.grid()

plt.show()