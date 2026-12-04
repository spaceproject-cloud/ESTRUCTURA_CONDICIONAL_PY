# Mostrar un mensaje segun la nota definitiva
nota_definitiva = float(input("Ingrese la nota definitiva: "))

print(f"Su nota definitiva es: {nota_definitiva}")

if nota_definitiva >= 4:
    print("Felicitaciones")
else:
    print("El profe no te quiere")
