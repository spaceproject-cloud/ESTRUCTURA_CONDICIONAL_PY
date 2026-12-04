# Calcular el descuento segun el tipo de articulo
precio = float(input("Ingrese el precio del articulo: "))

print("Tipo de articulo:")
print("1. Textil")
print("2. Electrodomestico")
print("3. Elementos de cocina")
print("4. Videojuego")
tipo = int(input("Seleccione una opcion: "))

if tipo == 1:
    porcentaje = 0
elif tipo == 2:
    porcentaje = 3.7
elif tipo == 3:
    porcentaje = 4.2
elif tipo == 4:
    porcentaje = 7.8
else:
    porcentaje = -1

if porcentaje == -1:
    print("Tipo de articulo no valido.")
else:
    descuento = precio * porcentaje / 100
    precio_final = precio - descuento
    print(f"Descuento: {descuento:.2f}")
    print(f"Precio final: {precio_final:.2f}")
