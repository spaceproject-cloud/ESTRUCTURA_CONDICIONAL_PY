# Verificar si un numero esta dentro de alguno de tres intervalos abiertos
min1 = int(input("Ingrese el minimo del intervalo 1: "))
max1 = int(input("Ingrese el maximo del intervalo 1: "))

min2 = int(input("Ingrese el minimo del intervalo 2: "))
max2 = int(input("Ingrese el maximo del intervalo 2: "))

min3 = int(input("Ingrese el minimo del intervalo 3: "))
max3 = int(input("Ingrese el maximo del intervalo 3: "))

x = int(input("Ingrese el numero x: "))

if (min1 < x < max1) or (min2 < x < max2) or (min3 < x < max3):
    print("x esta dentro de alguno de los intervalos.")
else:
    print("x esta fuera de los tres intervalos.")
