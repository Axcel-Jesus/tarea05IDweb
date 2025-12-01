def mcd(n1,n2):
    if(n2==0):
        return n1
    elif(n1==0):
        return n2
    else:
        return mcd(n2,n1%n2)
numero1 = int(input("Ingrese el primer numero: "))
numero2 = int(input("Ingrese el segundo numero: "))
print("El mcd es:", mcd(numero1,numero2))