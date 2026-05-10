# P1: solicitar la nota al usuario
nota = input("Ingrese una nota entre 1 y 7: ")

# P2: convertir el dato a número entero
nota = int(nota)

# P3: validar mientras la nota no sea correcta
while nota < 1 or nota > 7:
    print("Nota no válida. Debe estar entre 1 y 7.")
    nota = input("Ingrese una nota entre 1 y 7: ")
    nota = int(nota)

# P4: mostrar mensaje final
print(f"Nota registrada correctamente: {nota}")