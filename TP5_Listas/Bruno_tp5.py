notas = []

for i in range(10):
    nota = float(input(f"ingrese la nota del alumno {i+1}: "))
    notas.append(nota)

print("lista de notas:", notas)

promedio = sum(notas) / len(notas)
print("promedio:", promedio)

print("nota mas alta:", max(notas))
print("nota mas baja:", min(notas))

#--------------------------------------------

productos = []

for i in range(5):
    producto = input(f"ingrese el producto {i+1}: ")
    productos.append(producto)

productos_ordenados = sorted(productos)
print("productos ordenados:", productos_ordenados)

eliminar = input("ingrese el producto que desea eliminar: ")
if eliminar in productos:
    productos.remove(eliminar)
    print("lista actualizada:", productos)
else:
    print("producto no encontrado.")

#----------------------------------------------

import random

numeros = [random.randint(1, 100) for _ in range(15)]
print("numeros generados:", numeros)

pares = [n for n in numeros if n % 2 == 0]
impares = [n for n in numeros if n % 2 != 0]

print("numeros pares:", pares, "cantidad:", len(pares))
print("numeros impares:", impares, "cantidad:", len(impares))

#---------------------------------------------

datos = [1, 3, 5, 3, 7, 1, 9, 5, 3]

sin_repetidos = []
for d in datos:
    if d not in sin_repetidos:
        sin_repetidos.append(d)

print("lista sin repetidos:", sin_repetidos)

#---------------------------------------------

estudiantes = ["Ana", "Vale", "Lucas", "Franco", "Bruno", "Lucia", "Sofia", "Diego"]

accion = input("desea agregar un estudiante (agregar) o eliminar uno (eliminar)? ").lower()

if accion == "agregar":
    nuevo = input("Ingrese el nombre del nuevo estudiante: ")
    estudiantes.append(nuevo)
elif accion == "eliminar":
    eliminar = input("ingrese el nombre del estudiante a eliminar: ")
    if eliminar in estudiantes:
        estudiantes.remove(eliminar)
    else:
        print("estudiante no encontrado.")

print("lista final de estudiantes:", estudiantes)

#--------------------------------------------------------

numeros = [10, 20, 30, 40, 50, 60, 70]

ultimo = numeros[-1]
for i in range(len(numeros)-1, 0, -1):
    numeros[i] = numeros[i-1]
numeros[0] = ultimo

print("lista rotada:", numeros)

#----------------------------------------------------

temperaturas = []

for i in range(7):
    min_temp = float(input(f"ingrese la temperatura minima del dia {i+1}: "))
    max_temp = float(input(f"ingrese la temperatura maxima del dia {i+1}: "))
    temperaturas.append([min_temp, max_temp])

promedio_min = sum([fila[0] for fila in temperaturas]) / 7
promedio_max = sum([fila[1] for fila in temperaturas]) / 7

print(f"promedio temperaturas minimas: {promedio_min}")
print(f"promedio temperaturas maximas: {promedio_max}")

amplitudes = [fila[1] - fila[0] for fila in temperaturas]
dia_mayor_amplitud = amplitudes.index(max(amplitudes)) + 1
print(f"dia con mayor amplitud termica: {dia_mayor_amplitud}")

#----------------------------------------------------------------------------

notas = []

for i in range(5):
    estudiante = []
    for j in range(3):
        n = float(input(f"ingrese la nota del estudiante {i+1} en la materia {j+1}: "))
        estudiante.append(n)
    notas.append(estudiante)

for i, estudiante in enumerate(notas):
    promedio = sum(estudiante) / len(estudiante)
    print(f"promedio estudiante {i+1}: {promedio}")

for j in range(3):
    suma_materia = sum([notas[i][j] for i in range(5)])
    promedio_materia = suma_materia / 5
    print(f"promedio materia {j+1}: {promedio_materia}")

#-----------------------------------------------------------

tablero = [["-" for _ in range(3)] for _ in range(3)]

def mostrar_tablero():
    for fila in tablero:
        print(" ".join(fila))
    print()

for turno in range(9):
    jugador = "X" if turno % 2 == 0 else "O"
    mostrar_tablero()
    fila = int(input(f"jugador {jugador}, ingrese la fila (0-2): "))
    col = int(input(f"jugador {jugador}, ingrese la columna (0-2): "))
    if tablero[fila][col] == "-":
        tablero[fila][col] = jugador
    else:
        print("casilla ocupada, intente de nuevo.")
        turno -= 1  

mostrar_tablero()

#-------------------------------------------------------

ventas = []

for i in range(4):
    producto = []
    for j in range(7):
        v = float(input(f"ingrese ventas del producto {i+1} día {j+1}: "))
        producto.append(v)
    ventas.append(producto)

for i, producto in enumerate(ventas):
    total = sum(producto)
    print(f"total vendido producto {i+1}: {total}")

totales_dias = [sum([ventas[i][j] for i in range(4)]) for j in range(7)]
dia_mayor_venta = totales_dias.index(max(totales_dias)) + 1
print(f"dia con mayores ventas totales: {dia_mayor_venta}")

totales_productos = [sum(producto) for producto in ventas]
producto_mas_vendido = totales_productos.index(max(totales_productos)) + 1
print(f"producto mas vendido de la semana: {producto_mas_vendido}")