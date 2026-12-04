# Verificar si un numero esta dentro de un intervalo cerrado
minimo_valor = int(input("Ingrese el valor minimo: "))
maximo_valor = int(input("Ingrese el valor maximo: "))
x = int(input("Ingrese el numero x: "))

if minimo_valor <= x <= maximo_valor:
    print("x esta dentro del intervalo.")
else:
    print("x esta fuera del intervalo.")
