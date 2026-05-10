# 🟢 DES 20260430 PRG-301 jueves

### DES01: Validar edad

#### Problema
Crea un programa que solicite una edad y valide que sea mayor que 0.

#### Entrada
El programa debe pedir:
- Edad de la persona

#### Proceso
El programa debe:
- Convertir la edad a número entero
- Validar que la edad sea mayor que 0
- Volver a pedir la edad mientras el valor ingresado sea inválido
- Mostrar un mensaje de error cuando corresponda

#### Salida
El programa debe mostrar:
- Un mensaje de error si la edad es menor o igual a 0
- Un mensaje final cuando la edad sea válida

**⬇️ Entrada:**
```text
Ingrese su edad: -5
Ingrese su edad nuevamente: 0
Ingrese su edad nuevamente: 16
```

**⬆️ Salida:**
```text
Edad no válida. Debe ser mayor que 0.
Edad no válida. Debe ser mayor que 0.
Edad registrada correctamente: 16
```

---

### DES02: Validar nota

#### Problema
Crea un programa que solicite una nota y valide que esté entre 1 y 7.

#### Entrada
El programa debe pedir:
- Nota del estudiante

#### Proceso
El programa debe:
- Convertir la nota a número entero
- Validar que la nota esté entre 1 y 7
- Volver a pedir la nota mientras el valor ingresado sea inválido
- Mostrar un mensaje de error cuando corresponda

#### Salida
El programa debe mostrar:
- Un mensaje de error si la nota es menor que 1 o mayor que 7
- Un mensaje final cuando la nota sea válida

**⬇️ Entrada:**
```text
Ingrese una nota entre 1 y 7: 9
Ingrese una nota entre 1 y 7: 0
Ingrese una nota entre 1 y 7: 6
```

**⬆️ Salida:**
```text
Nota no válida. Debe estar entre 1 y 7.
Nota no válida. Debe estar entre 1 y 7.
Nota registrada correctamente: 6
```

---

### DES03: Validar cantidad de productos

#### Problema
Crea un programa que solicite una cantidad de productos y valide que sea mayor que 0.

#### Entrada
El programa debe pedir:
- Cantidad de productos

#### Proceso
El programa debe:
- Convertir la cantidad a número entero
- Validar que la cantidad sea mayor que 0
- Volver a pedir la cantidad mientras el valor ingresado sea inválido
- Mostrar un mensaje de error cuando corresponda

#### Salida
El programa debe mostrar:
- Un mensaje de error si la cantidad es menor o igual a 0
- Un mensaje final cuando la cantidad sea válida

**⬇️ Entrada:**
```text
Ingrese la cantidad de productos: -2
Ingrese la cantidad de productos nuevamente: 0
Ingrese la cantidad de productos nuevamente: 4
```

**⬆️ Salida:**
```text
Cantidad no válida. Debe ser mayor que 0.
Cantidad no válida. Debe ser mayor que 0.
Cantidad registrada correctamente: 4
```

---

### DES04: Validar opción de menú

#### Problema
Crea un programa que muestre un menú y valide que el usuario ingrese una opción entre 1 y 3.

#### Entrada
El programa debe pedir:
- Una opción del menú

#### Proceso
El programa debe:
- Mostrar un menú con tres opciones
- Convertir la opción a número entero
- Validar que la opción esté entre 1 y 3
- Volver a pedir la opción mientras el valor ingresado sea inválido
- Mostrar un mensaje de error cuando corresponda

#### Salida
El programa debe mostrar:
- El menú de opciones
- Un mensaje de error si la opción no es válida
- Un mensaje final cuando la opción sea válida

**Menú del programa:**
```text
Seleccione una opción:
1. Saludar
2. Despedirse
3. Salir
```

**⬇️ Entrada:**
```text
Ingrese una opción: 5
Ingrese una opción: 0
Ingrese una opción: 2
```

**⬆️ Salida:**
```text
Seleccione una opción:
1. Saludar
2. Despedirse
3. Salir
Opción no válida. Debe ingresar 1, 2 o 3.
Opción no válida. Debe ingresar 1, 2 o 3.
Opción seleccionada correctamente: 2
```
