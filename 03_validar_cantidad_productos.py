# P1: solicitar la cantidad de productos
cantidad = input("Ingrese la cantidad de productos: ")

# P2: convertir el dato a número entero
cantidad = int(cantidad)

# P3: validar mientras la cantidad no sea correcta
while cantidad <= 0:
    print("Cantidad no válida. Debe ser mayor que 0.")
    cantidad = input("Ingrese la cantidad de productos nuevamente: ")
    cantidad = int(cantidad)

# P4: mostrar mensaje final
print(f"Cantidad registrada correctamente: {cantidad}")