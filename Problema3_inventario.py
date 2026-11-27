# Programa para calcular el reabastecimiento de inventario
# Curso: Fundamentos de Programación - Fase 5

# Matriz con formato: [Codigo, Nombre del articulo, Stock actual, Stock minimo]

inventario = [
    ["A01", "Teclado USB", 8, 15],
    ["A02", "Mouse optico", 20, 15],
    ["A03", "Monitor 24 pulgadas", 4, 10],
    ["A04", "Cable HDMI", 12, 12],
    ["A05", "Memoria USB 32GB", 5, 18]
]

# Funcion que calcula cuantas unidades se deben pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad

# Salida de resultados
print("--- INFORME DE REABASTECIMIENTO DE INVENTARIO ---")
for articulo in inventario:
    nombre = articulo[1]
    actual = articulo[2]
    minimo = articulo[3]
    
    pedir = calcular_pedido(actual, minimo)
    print(f"Articulo: {nombre} | Cantidad a pedir: {pedir} unidades")