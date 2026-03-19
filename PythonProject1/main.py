# Матриця системи
A = [
[-1, 1, 1, 1],
[2, 1, 2, 3],
[3, 2, 1, 2],
[4, 3, 2, 1]
]

b = [4, 1, 1, -5]


# -----------------------
# Визначник (рекурсія)
# -----------------------
def determinant(m):
    if len(m) == 1:
        return m[0][0]

    if len(m) == 2:
        return m[0][0]*m[1][1] - m[0][1]*m[1][0]

    det = 0

    for c in range(len(m)):
        minor = []
        for r in range(1, len(m)):
            row = m[r][:c] + m[r][c+1:]
            minor.append(row)

        det += ((-1)**c) * m[0][c] * determinant(minor)

    return det


# -----------------------
# Метод Крамера
# -----------------------
def kramer(A, b):
    n = len(A)
    detA = determinant(A)

    x = []

    for i in range(n):
        Ai = [row[:] for row in A]

        for j in range(n):
            Ai[j][i] = b[j]

        xi = determinant(Ai) / detA
        x.append(xi)

    return x


# -----------------------
# Метод Гауса
# -----------------------
def gauss(A, b):
    n = len(b)

    A = [row[:] for row in A]
    b = b[:]

    for i in range(n):
        for j in range(i+1, n):
            factor = A[j][i] / A[i][i]

            for k in range(i, n):
                A[j][k] -= factor * A[i][k]

            b[j] -= factor * b[i]

    x = [0]*n

    for i in range(n-1, -1, -1):
        s = b[i]

        for j in range(i+1, n):
            s -= A[i][j] * x[j]

        x[i] = s / A[i][i]

    return x


# -----------------------
# Метод Жордано-Гауса
# -----------------------
def gauss_jordan(A, b):
    n = len(b)

    M = [A[i] + [b[i]] for i in range(n)]

    for i in range(n):

        pivot = M[i][i]

        for j in range(n+1):
            M[i][j] /= pivot

        for k in range(n):
            if k != i:
                factor = M[k][i]

                for j in range(n+1):
                    M[k][j] -= factor * M[i][j]

    return [M[i][n] for i in range(n)]


# -----------------------
# Обернена матриця
# -----------------------
def inverse_matrix(A):

    n = len(A)

    M = [A[i] + [1 if i == j else 0 for j in range(n)] for i in range(n)]

    for i in range(n):

        pivot = M[i][i]

        for j in range(2*n):
            M[i][j] /= pivot

        for k in range(n):
            if k != i:
                factor = M[k][i]

                for j in range(2*n):
                    M[k][j] -= factor * M[i][j]

    inv = [row[n:] for row in M]

    return inv


def multiply_matrix_vector(A, b):
    result = []

    for row in A:
        s = 0
        for i in range(len(b)):
            s += row[i] * b[i]
        result.append(s)

    return result


def inverse_method(A, b):
    A_inv = inverse_matrix(A)
    return multiply_matrix_vector(A_inv, b)


# -----------------------
# Вивід результатів
# -----------------------
print("Метод Крамера:", kramer(A, b))
print("Метод Гауса:", gauss(A, b))
print("Метод Жордано-Гауса:", gauss_jordan(A, b))
print("Метод оберненої матриці:", inverse_method(A, b))