suma = 0
while True:
    numero=input("Ingrese un numero: ")
    try:
        int(numero)
        numero=int(numero)
        if(numero>1):
            for i in range(1,numero+1):
                if(i%2==0):
                    suma=suma+i
        else:
            print("El numero debe ser mayor a 1")
            continue
        break
    except:
        print("Se debe ingresar un numero entero positivo")
print("La suma de los numeros pares es:", suma)