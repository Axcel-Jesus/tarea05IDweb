def promedio_ponderado(notas,pesos):
    notafinal=0
    for nota in notas:
        notafinal+=nota*pesos[notas.index(nota)]/100
    return notafinal
print("ingrese sus notas y asegurese de que la suma de los pesos sea 100%")
nota1=float(input("Ingrese la nota de la primera prueba: "))
nota2=float(input("Ingrese la nota de la segunda prueba: "))
nota3=float(input("Ingrese la nota de la tercera prueba: "))
peso1=float(input("Ingrese el peso de la primera prueba: "))
peso2=float(input("Ingrese el peso de la segunda prueba: "))
peso3=float(input("Ingrese el peso de la tercera prueba: "))
notas=[nota1,nota2,nota3]
pesos=[peso1,peso2,peso3]
print("El promedio ponderado es:",promedio_ponderado(notas,pesos))
