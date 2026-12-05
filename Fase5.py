# Fundamentos de Programación (213022) - Fase 5
# Kevin Santiago Zamora Ramirez
# Problema 3: Cálculo de reabastecimiento de inventario

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Calcula la cantidad  de unidades a solicitar para un artículo.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def informe_reabastecimiento(matriz_inventario):
    """
    Recorre la matriz de inventario y muestra el informe de reabastecimiento.
    """
    print("=================================================================")
    print("INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=================================================================")

    #ciclo para tomar cada item de la matriz
    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)

        print(f"Artículo: {nombre} ({codigo}) -> Cantidad a solicitar: {cantidad_pedir} unidades")

    print("=================================================================")


def main():
    # Matriz con 5 artículos
    #[Código, Nombre, Stock actual, Stock mínimo requerido]
    inventario = [
        ["A-001", "Teclado mecánico", 12, 20],
        ["A-002", "Mouse inalámbrico", 35, 30],
        ["A-003", "Monitor LED 24 pulgadas", 8, 15],
        ["A-004", "Cable HDMI 2.0 (2m)", 25, 25],
        ["A-005", "Memoria USB 64GB", 4, 18]
    ]

    informe_reabastecimiento(inventario)


if __name__ == "__main__":
    main()