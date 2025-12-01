def pedir_cantidad_estudiantes():
    while True:
        try:
            n = int(input("¿Cuántos estudiantes deseas ingresar?: "))
            if n > 0:
                return n
            print("Debe ser un número positivo.")
        except:
            print("Entrada inválida.")


def leer_estudiante():
    """Lee un nombre y una nota válidos."""
    nombre = input("Nombre del estudiante: ")

    while True:
        try:
            nota = float(input("Ingrese su nota entre 0 y 20: "))
            if 0 <= nota <= 20:
                return nombre, nota
            print("La nota debe estar entre 0 y 20.")
        except:
            print("Entrada inválida.")


def agregar_estudiante(diccionario):
    nombre, nota = leer_estudiante()
    diccionario[nombre] = nota


def ingresar_estudiantes():
    dicc = {}
    cantidad = pedir_cantidad_estudiantes()
    for _ in range(cantidad):
        agregar_estudiante(dicc)
    return dicc
def mostrar_estudiantes(diccionario):
    print("\nEstudiantes:")
    for nombre, nota in diccionario.items():
        print(f"{nombre}: {nota}")


def obtener_mejor_estudiante(diccionario):
    return max(diccionario, key=diccionario.get)


def calcular_promedio(diccionario):
    notas = diccionario.values()
    return sum(notas) / len(notas)

estudiantes = ingresar_estudiantes()
mostrar_estudiantes(estudiantes)
mejor = obtener_mejor_estudiante(estudiantes)
print(f"\nMejor estudiante: {mejor} con nota {estudiantes[mejor]}")
promedio = calcular_promedio(estudiantes)
print(f"Promedio general: {promedio:.2f}")
