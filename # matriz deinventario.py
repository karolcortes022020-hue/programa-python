#  matriz deinventario
inventario = [
    [101, "Arroz", 5, 10],
    [102, "Azucar", 20, 15],
    [103, "Cafe", 3, 8],
    [104, "Leche", 12, 12],
    [105, "Aceite", 1, 6]
]

# Funcion para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar pedidos
print("LISTA DE PEDIDOS")

for articulo in inventario:

    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    print(nombre, "- Cantidad a pedir:", cantidad)