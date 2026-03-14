# Programa para registrar un producto en un inventario simple
# Se piden nombre, precio y cantidad, y luego se calcula el costo total

# Solicitar el nombre del producto
nombre = input("Ingrese el nombre del producto: ")

# Solicitar y validar el precio
while True:
    try:
        precio = float(input("Ingrese el precio del producto: "))
        break
    except ValueError:
        print("Por favor ingrese un número válido para el precio.")

# Solicitar y validar la cantidad
while True:
    try:
        cantidad = int(input("Ingrese la cantidad del producto: "))
        break
    except ValueError:
        print("Por favor ingrese un número entero para la cantidad.")

# Calcular el costo total
costo_total = precio * cantidad

# Mostrar los resultados
print("\n--- Información del producto ---")
print(f"Producto: {nombre} | Precio: {precio} | Cantidad: {cantidad} | Total: {costo_total}")

# Este programa permite registrar un producto ingresando su nombre,
# precio y cantidad. Después calcula el costo total multiplicando
# el precio por la cantidad y muestra la información en la consola.