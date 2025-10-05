import numpy as np

# =========================
# FUNCIONES DE VECTORES
# =========================
def ingresar_vectores():
    while True:
        try:
            n_vectores = int(input("Ingrese la cantidad de vectores: "))
            longitud = int(input("Ingrese la longitud de los vectores: "))
            if n_vectores <= 0 or longitud <= 0:
                print("Error: Los valores deben ser positivos y mayores que cero.")
                continue
            break
        except ValueError:
            print("Error: Ingrese solo números enteros válidos.")
    
    vectores = []
    for i in range(n_vectores):
        print(f"\n--- Ingrese los valores para el Vector {i + 1} ---")
        while True:
            try:
                valores = []
                for j in range(longitud):
                    valor_str = input(f"Valor {j + 1}: ")
                    if "." in valor_str or "," in valor_str:
                        raise ValueError("No se permiten números decimales.")
                    valor = int(valor_str)
                    if valor <= 0:
                        raise ValueError("No se permiten ceros ni negativos.")
                    valores.append(valor)
                vectores.append(np.array(valores))
                break
            except ValueError as e:
                print(f"Error: {e}")
    return vectores


def menu_vectores():
    print("\n--- MENÚ DE OPERACIONES CON VECTORES ---")
    print("1. Ingresar nuevos vectores")
    print("2. Suma de vectores")
    print("3. Resta de vectores (solo si hay 2)")
    print("4. Multiplicación por escalar")
    print("5. Producto punto (solo si hay 2)")
    print("6. Mostrar vectores")
    print("0. Salir / Volver al menú principal")
    return input("Seleccione una opción: ")


def calculadora_vectores():
    print("\n=== CALCULADORA DE VECTORES ===")
    vectores = ingresar_vectores()
    n_vectores = len(vectores)

    while True:
        opcion = menu_vectores()

        if opcion == "1":
            vectores = ingresar_vectores()
            n_vectores = len(vectores)

        elif opcion == "2":
            resultado = np.sum(vectores, axis=0)
            print(f"\nResultado de la suma: {resultado}")

        elif opcion == "3":
            if n_vectores != 2:
                print("La resta solo se puede ejecutar con 2 vectores.")
            else:
                resultado = vectores[0] - vectores[1]
                print(f"\nResultado de la resta (vector1 - vector2): {resultado}")

        elif opcion == "4":
            try:
                escalar_str = input("Ingrese el escalar: ")
                if "." in escalar_str or "," in escalar_str:
                    raise ValueError("No se permiten números decimales.")
                escalar = int(escalar_str)
                if escalar <= 0:
                    raise ValueError("No se permiten ceros ni negativos.")
                indice = int(input(f"¿Qué vector desea multiplicar? (1-{n_vectores}): ")) - 1
                if 0 <= indice < n_vectores:
                    resultado = escalar * vectores[indice]
                    print(f"\nResultado: {escalar} × Vector{indice + 1} = {resultado}")
                else:
                    print("Índice fuera de rango.")
            except ValueError as e:
                print(f"Error: {e}")

        elif opcion == "5":
            if n_vectores == 2:
                resultado = np.dot(vectores[0], vectores[1])
                print(f"\nResultado del producto punto: {resultado}")
            else:
                print("El producto punto solo está disponible con 2 vectores.")

        elif opcion == "6":
            print("\n--- VECTORES ACTUALES ---")
            for i, v in enumerate(vectores):
                print(f"Vector {i + 1}: {v}")

        elif opcion == "0":
            print("Saliendo de la calculadora de vectores...")
            break

        else:
            print("Opción no válida. Intente nuevamente.")


# =========================
# FUNCIONES DE MATRICES
# =========================
def ingresar_matriz():
    while True:
        try:
            filas = int(input("Ingrese el número de filas: "))
            columnas = int(input("Ingrese el número de columnas: "))
            if filas <= 0 or columnas <= 0:
                print("Error: Los valores deben ser positivos y mayores que cero.")
                continue
            break
        except ValueError:
            print("Error: Ingrese solo números enteros válidos.")
    
    matriz = []
    print("\nIngrese los valores de la matriz (solo enteros positivos, sin ceros ni decimales):")
    for i in range(filas):
        fila = []
        for j in range(columnas):
            while True:
                try:
                    valor_str = input(f"Elemento [{i+1}, {j+1}]: ")
                    if "." in valor_str or "," in valor_str:
                        raise ValueError("No se permiten números decimales.")
                    valor = int(valor_str)
                    if valor <= 0:
                        raise ValueError("No se permiten ceros ni negativos.")
                    fila.append(valor)
                    break
                except ValueError as e:
                    print(f"Error: {e}")
        matriz.append(fila)
    return np.array(matriz)


def menu_matrices():
    print("\n--- MENÚ DE OPERACIONES CON MATRICES ---")
    print("1. Ingresar nuevas matrices")
    print("2. Suma de matrices")
    print("3. Resta de matrices")
    print("4. Multiplicación de matrices")
    print("5. Transpuesta de una matriz")
    print("6. Mostrar matrices actuales")
    print("0. Salir / Volver al menú principal")
    return input("Seleccione una opción: ")


def calculadora_matrices():
    print("\n=== CALCULADORA DE MATRICES ===")
    print("Primero ingrese dos matrices.")
    A = ingresar_matriz()
    B = ingresar_matriz()

    while True:
        opcion = menu_matrices()

        if opcion == "1":
            A = ingresar_matriz()
            B = ingresar_matriz()

        elif opcion == "2":
            if A.shape == B.shape:
                print(f"\nResultado de la suma:\n{A + B}")
            else:
                print("Error: Las matrices deben tener las mismas dimensiones.")

        elif opcion == "3":
            if A.shape == B.shape:
                print(f"\nResultado de la resta:\n{A - B}")
            else:
                print("Error: Las matrices deben tener las mismas dimensiones.")

        elif opcion == "4":
            if A.shape[1] == B.shape[0]:
                print(f"\nResultado de la multiplicación:\n{A @ B}")
            else:
                print("Error: El número de columnas de A debe coincidir con el número de filas de B.")

        elif opcion == "5":
            print("\n--- TRANSPOSTAS ---")
            print("Transpuesta de A:")
            print(A.T)
            print("\nTranspuesta de B:")
            print(B.T)

        elif opcion == "6":
            print("\nMatriz A:")
            print(A)
            print("\nMatriz B:")
            print(B)

        elif opcion == "0":
            print("Saliendo de la calculadora de matrices...")
            break

        else:
            print("Opción no válida. Intente nuevamente.")


# =========================
# MENÚ PRINCIPAL
# =========================
def main():
    while True:
        print("\n========== CALCULADORA GENERAL ==========")
        print("1. Calculadora de Vectores")
        print("2. Calculadora de Matrices")
        print("0. Salir del programa")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            calculadora_vectores()
        elif opcion == "2":
            calculadora_matrices()
        elif opcion == "0":
            print("Programa finalizado. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()
