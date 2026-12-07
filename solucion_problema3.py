"""
===============================================================================
UNAD - Universidad Nacional Abierta y a Distancia
Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
Programa: Ingeniería de Sistemas
Curso: Fundamentos de Programación (Código: 213022)
Grupo Colaborativo: 213022_672
Fase 5 - Evaluación Final POA
Estudiante: JORGE DANIEL OCHOA LESMES
Cédula: 80817441 | CEAD: IBAGUÉ
Problema Seleccionado: Problema 3 - Reabastecimiento de Inventario
===============================================================================
"""


def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    """Calcula la cantidad exacta de unidades a solicitar para un artículo.

    Parámetros:
        stock_actual (int): Unidades disponibles actualmente en inventario.
        stock_minimo (int): Unidades mínimas requeridas para la operación.

    Retorna:
        int: Cantidad a pedir (diferencia si hay faltante, 0 si satisface el
        mínimo).
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def inicializar_inventario() -> list:
    """Construye y retorna la matriz inicial de inventario con 5 artículos.

    Estructura por fila: [Código del artículo, Nombre del artículo, Stock
    actual, Stock mínimo]
    """
    matriz_inventario = [
        ["ART-001", "Teclado Mecánico RGB", 12, 15],
        ["ART-002", "Mouse Óptico Ergonómico", 5, 20],
        ["ART-003", "Monitor 24 Pulgadas FHD", 8, 8],
        ["ART-004", "Disco Duro Externo 1TB", 3, 10],
        ["ART-005", "Auriculares Estéreo USB", 25, 12],
    ]
    return matriz_inventario


def solicitar_datos_articulo_usuario() -> list:
    """Permite al usuario ingresar un nuevo artículo con validación de entradas
    mediante captura de excepciones.
    """
    print("\n--- INGRESO DE NUEVO ARTÍCULO AL INVENTARIO ---")
    codigo = input("Ingrese el código del artículo (ej. ART-006): ").strip()
    nombre = input("Ingrese el nombre del artículo: ").strip()

    while True:
        try:
            stock_actual = int(input("Ingrese el stock actual (entero >= 0): "))
            if stock_actual < 0:
                print("Error: El stock actual no puede ser un número negativo.")
                continue
            break
        except ValueError:
            print(
                "Error de entrada: Debe ingresar un valor numérico entero"
                " válido."
            )

    while True:
        try:
            stock_minimo = int(
                input("Ingrese el stock mínimo requerido (entero >= 0): ")
            )
            if stock_minimo < 0:
                print("Error: El stock mínimo no puede ser un número negativo.")
                continue
            break
        except ValueError:
            print(
                "Error de entrada: Debe ingresar un valor numérico entero"
                " válido."
            )

    return [codigo, nombre, stock_actual, stock_minimo]


def generar_informe_reabastecimiento(matriz_inventario: list) -> None:
    """Recorre la matriz de inventario, invoca la función modular de cálculo e
    imprime en consola el informe formateado de unidades a reabastecer.
    """
    print("\n" + "=" * 70)
    print("        INFORME GENERAL DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 70)
    print(
        f"{'CÓDIGO':<10} | {'NOMBRE DEL ARTÍCULO':<26} | {'ACTUAL':<7} |"
        f" {'MÍNIMO':<7} | {'A PEDIR':<7}"
    )
    print("-" * 70)

    total_articulos_pedir = 0
    total_unidades_pedir = 0

    for fila in matriz_inventario:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = int(fila[2])
        stock_minimo = int(fila[3])

        # Invocación de la función modular de lógica de negocio
        cantidad_solicitar = calcular_cantidad_a_pedir(
            stock_actual, stock_minimo
        )

        if cantidad_solicitar > 0:
            total_articulos_pedir += 1
            total_unidades_pedir += cantidad_solicitar

        print(
            f"{codigo:<10} | {nombre:<26} | {stock_actual:<7} |"
            f" {stock_minimo:<7} | {cantidad_solicitar:<7}"
        )

    print("=" * 70)
    print(
        "RESUMEN OPERATIVO: "
        f"{total_articulos_pedir} artículo(s) requieren reabastecimiento urgente."
    )
    print(
        "TOTAL DE UNIDADES A SOLICITAR A PROVEEDORES: "
        f"{total_unidades_pedir} unidades."
    )
    print("=" * 70 + "\n")


def menu_principal():
    """Controla la navegación y ejecución principal del programa interactivo."""
    inventario = inicializar_inventario()

    while True:
        print("\n=== SISTEMA DE GESTIÓN DE INVENTARIOS UNAD ===")
        print("1. Generar informe de reabastecimiento")
        print("2. Registrar nuevo artículo en el inventario")
        print("3. Salir")

        opcion = input("Seleccione una opción (1-3): ").strip()

        if opcion == "1":
            generar_informe_reabastecimiento(inventario)
        elif opcion == "2":
            nuevo_articulo = solicitar_datos_articulo_usuario()
            inventario.append(nuevo_articulo)
            print(
                f"\n¡Éxito! El artículo '{nuevo_articulo[1]}' ha sido registrado"
                " en la matriz."
            )
        elif opcion == "3":
            print(
                "\nFinalizando el sistema de gestión de inventarios. ¡Hasta"
                " pronto!"
            )
            break
        else:
            print("Opción no válida. Por favor, ingrese un número entre 1 y 3.")


if __name__ == "__main__":
    menu_principal()
