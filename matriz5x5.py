def leer_entero(msg: str) -> int:
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("Entrada inválida. Debe ser un número entero. Intente de nuevo.")

N = 5
matriz = [[0 for _ in range(N)] for _ in range(N)]

print("=== Ingreso de datos para una matriz 5x5 ===")
for i in range(N):
    for j in range(N):
        matriz[i][j] = leer_entero(f"Ingrese un entero para la posición [{i}][{j}]: ")

print("\nMatriz ingresada:")
# ancho dinámico para alinear columnas
ancho = max(len(str(x)) for fila in matriz for x in fila) + 1

# Encabezado de columnas
print("    " + "".join(f"{('c'+str(j)):>{ancho}}" for j in range(N)))
print("    " + "─"* (ancho * N))

# Filas con índice
for i in range(N):
    print(f"f{i:<2} " + "".join(f"{matriz[i][j]:>{ancho}}" for j in range(N)))