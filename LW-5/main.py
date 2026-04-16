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
    f_x = newton_poly(coef, x_data, x0)
    f_x_plus = newton_poly(coef, x_data, x0 + h)
    f_x_minus = newton_poly(coef, x_data, x0 - h)
    first = (f_x_plus - f_x_minus) / (2 * h)
    second = (f_x_plus - 2*f_x + f_x_minus) / (h*h)
    return first, second

points = [3.45, 3.75, 3.24, 3.2]
coef = divided_differences(x, y)

for p in points:
    f1, f2 = derivatives(coef, x, p)
    print(p, round(f1, 5), round(f2, 5))
