edad = float(input("Ingrese su edad: "))
if edad<0:
    print("La edad no puede ser negativa")
elif edad<13:
    print("eres un niño")
elif edad<18:
    print("eres un adolescente")
elif edad<61:
    print("eres un adulto")
else:
    print("eres un adulto mayor")