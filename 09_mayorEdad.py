# Determinar si una persona es mayor de edad
nombre = input("Escribe tu nombre: ")
edad = float(input("Escribe tu edad: "))

if edad >= 18:
    print(nombre, "tienes", edad, "eres mayor de edad.")
else:
    print(nombre, "tienes", edad, "eres menor de edad.")
