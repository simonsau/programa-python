
inventario = [
    [101, "Teclado", 5, 10],
    [102, "Mouse", 15, 10],
    [103, "Monitor", 3, 8],
    [104, "Impresora", 4, 6],
    [105, "Memoria USB", 20, 12]
]

def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0

def mostrar_inventario(datos_inventario):
    print("============================================================")
    print("               SISTEMA DE CONTROL DE INVENTARIO")
    print("============================================================")
    print("Articulo       Stock actual   Stock minimo     A pedir")
    print("------------------------------------------------------------")
    for articulo in datos_inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        cantidad_pedir = calcular_reabastecimiento(stock_actual, stock_minimo)
        print(nombre, "        ", stock_actual, "            ", stock_minimo, "          ", cantidad_pedir)
    print("------------------------------------------------------------")
    print("Proceso de inventario finalizado.")

mostrar_inventario(inventario)
