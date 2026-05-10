# P1: solicitar la edad al usuario
edad = input("Ingrese su edad: ")

# P2: convertir el dato a número entero
edad = int(edad)

# P3: validar mientras la edad no sea correcta
while edad <= 0:
    print("Edad no válida. Debe ser mayor que 0.")
    edad = input("Ingrese su edad nuevamente: ")
    edad = int(edad)

# P4: mostrar mensaje final
print(f"Edad registrada correctamente: {edad}")