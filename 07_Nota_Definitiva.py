# Clasificar una nota en el rango de 0.0 a 5.0
nota = float(input("Ingrese la nota definitiva (0.0 a 5.0): "))

if 0 <= nota <= 5:
    if nota < 3.0:
        print("Insuficiente")
    elif nota <= 3.5:
        print("Aceptable")
    elif nota <= 4.0:
        print("Sobresaliente")
    else:
        print("Excelente")
else:
    print("Nota no valida. Debe estar entre 0.0 y 5.0.")
