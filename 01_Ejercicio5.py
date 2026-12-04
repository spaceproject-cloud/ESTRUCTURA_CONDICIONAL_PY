# Verificar si una ecuacion cuadratica tiene soluciones reales
a = float(input("Ingrese el valor de a: "))
b = float(input("Ingrese el valor de b: "))
c = float(input("Ingrese el valor de c: "))

discriminante = b ** 2 - 4 * a * c

if a != 0 and discriminante >= 0:
    print("La ecuacion tiene solucion real.")
else:
    print("La ecuacion no tiene solucion real.")
