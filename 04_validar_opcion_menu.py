# P1: mostrar el menú
print("Seleccione una opción:")
print("1. Saludar")
print("2. Despedirse")
print("3. Salir")

# P2: solicitar la opción al usuario
opcion = input("Ingrese una opción: ")

# P3: convertir el dato a número entero
opcion = int(opcion)

# P4: validar mientras la opción no sea correcta
while opcion < 1 or opcion > 3:
    print("Opción no válida. Debe ingresar 1, 2 o 3.")
    opcion = input("Ingrese una opción: ")
    opcion = int(opcion)

# P5: mostrar mensaje final
print(f"Opción seleccionada correctamente: {opcion}")