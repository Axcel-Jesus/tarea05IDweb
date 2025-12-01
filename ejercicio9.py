def invertir_cadena(cadena):
    invertida = ""
    for char in cadena:
        invertida = char + invertida
    return invertida
texto = input("Ingresa una palabra o frase: ")
print("Texto invertido:", invertir_cadena(texto))
