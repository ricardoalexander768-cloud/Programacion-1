import numpy as np

n = 5   
print("Triángulo lleno")
matriz = np.full((n, 2*n-1), ' ', dtype="U1")

for i in range(n):
    for j in range(n-i-1, n+i):
        matriz[i, j] = "*"

for fila in matriz:
    print("".join(fila))


print("\nTriángulo hueco")
matriz = np.full((n, 2*n-1), ' ', dtype="U1")

for fila in range(n):
    for columna in range(2*n-1):
        if fila == n-1 or columna == n-1-fila or columna == n-1+fila:
            matriz[fila, columna] = "*"

for fila in matriz:
    print("".join(fila))

print("\nTriángulo invertido hueco")
matriz = np.full((n, 2*n-1), ' ', dtype="U1")

for fila in range(n):
    for columna in range(2*n-1):
        if fila == 0 or columna == fila or columna == 2*n-2-fila:
            matriz[fila, columna] = "*"

for fila in matriz:
    print("".join(fila))


print("\nReloj de arena lleno")
matriz = np.full((2*n-1, 2*n-1), ' ', dtype="U1")

for fila in range(2*n-1):
    if fila < n:
        k = fila
    else:
        k = 2*n-2-fila
    for columna in range(2*n-1):
        if k <= columna <= 2*n-2-k:
            matriz[fila, columna] = "*"

for fila in matriz:
    print("".join(fila))


print("\nReloj de arena hueco")
matriz = np.full((2*n-1, 2*n-1), ' ', dtype="U1")

for fila in range(2*n-1):
    if fila < n:
        k = fila
    else:
        k = 2*n-2-fila
    for columna in range(2*n-1):
        if fila == 0 or fila == 2*n-2 or columna == k or columna == 2*n-2-k:
            matriz[fila, columna] = "*"

for fila in matriz:
    print("".join(fila))

print("\nRombo lleno")
matriz = np.full((2*n-1, 2*n-1), ' ', dtype="U1")

for fila in range(2*n-1):
    if fila < n:
        k = n-1-fila
    else:
        k = fila-(n-1)
    for columna in range(2*n-1):
        if k <= columna <= 2*n-2-k:
            matriz[fila, columna] = "*"

for fila in matriz:
    print("".join(fila))


print("\nCasa")
matriz = np.full((17, 25), ' ', dtype="U1")


for i in range(8):
    matriz[i, 12-i] = "*"
    matriz[i, 12+i] = "*"
matriz[8, 3:22] = "*"         


matriz[9:16, 5] = "*"
matriz[9:16, 19] = "*"
matriz[16, :] = "*"


matriz[10, 7:10] = "*"
matriz[12, 7:10] = "*"
matriz[10:13, 7] = "*"
matriz[10:13, 9] = "*"


matriz[10, 15:18] = "*"
matriz[12, 15:18] = "*"
matriz[10:13, 15] = "*"
matriz[10:13, 17] = "*"


matriz[13, 11:14] = "*"
matriz[13:16, 11] = "*"
matriz[13:16, 13] = "*"

for fila in matriz:
    print("".join(fila))
# ver tu casita
