# Verificar si un numero pertenece a alguno de tres rangos
x = float(input("Ingrese el numero: "))

if (3.5 < x <= 7.8) or (4.5 <= x < 9.3) or (23.4 <= x <= 45.3):
    print("Si esta dentro de los rangos.")
else:
    print("No esta dentro de los rangos.")
