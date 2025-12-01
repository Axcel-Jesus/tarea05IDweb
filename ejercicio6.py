numero = int(input("Ingrese un numero: "))
suma = 0
for i in range(1,numero+1):
    if(i%2==0):
        suma=suma+i
print("La suma de los numeros pares es:", suma)