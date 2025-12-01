def contar_vocales(cadena):
    cadena=cadena.lower()
    contador=0
    vocales=[0,0,0,0,0]
    for char in cadena:
        if char in "a":
            vocales[0]=vocales[0]+1
            contador=contador+1
        elif char in "e":
            vocales[1]=vocales[1]+1
            contador=contador+1
        elif char in "i":
            vocales[2]=vocales[2]+1
            contador=contador+1
        elif char in "o":
            vocales[3]=vocales[3]+1
            contador=contador+1
        elif char in "u":
            vocales[4]=vocales[4]+1
            contador=contador+1
    return contador,vocales
texto = input("Ingrese una palabra: ")
contador,vocales=contar_vocales(texto)
print("El texto tiene",contador,"caracteres")
print("Las vocales son:\na:",vocales[0],"\ne:",vocales[1],"\ni:",vocales[2],"\no:",vocales[3],"\nu:",vocales[4])