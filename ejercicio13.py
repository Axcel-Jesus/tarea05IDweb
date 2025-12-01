def esPrimo(numero):
    if numero<2:
        return False
    for i in range(2,numero):
        if numero%i==0:
            return False
    return True

def primos_en_rango(inicio, fin):
    lista = []
    for num in range(inicio, fin + 1):
        if esPrimo(num):
            lista.append(num)
    return lista

ini = int(input("Inicio: "))
fin = int(input("Fin: "))

print("Primos en el rango:", primos_en_rango(ini, fin))
