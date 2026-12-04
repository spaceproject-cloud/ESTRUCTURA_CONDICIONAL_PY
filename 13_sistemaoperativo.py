# Identificar el sistema operativo mediante una letra
letra = input("Ingrese la letra (A para Android, I para iOS): ").strip()

if letra == "a" or letra == "A":
    print("Android")
elif letra == "i" or letra == "I":
    print("iOS")
else:
    print("Opcion invalida.")
