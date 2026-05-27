# Problema 3: Auditoría de Inventario y Reabastecimiento

def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

inventario = [
    ["A001", "Cuadernos", 10, 20],
    ["A002", "Lapices", 30, 25],
    ["A003", "Borradores", 5, 15],
    ["A004", "Marcadores", 12, 12],
    ["A005", "Carpetas", 8, 18]
]

print("LISTA DE PEDIDOS")
print("-" * 30)

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("Artículo:", nombre)
    print("Cantidad a solicitar:", cantidad_pedir)
    print("-" * 30)
