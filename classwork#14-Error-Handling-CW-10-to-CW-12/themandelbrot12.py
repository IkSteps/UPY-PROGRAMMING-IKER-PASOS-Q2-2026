import sys
from PIL import Image

config = {}

try:
    with open("config12.txt", "r") as archivo:
        archivo.readline()

        for linea in archivo:
            clave, valor = linea.strip().split("=")
            config[clave] = float(valor) if "." in valor else int(valor)
except FileNotFoundError:
    print("No se encontró el archivo config12.txt")
    sys.exit(1)

try:
    with open("clase.csv", "r") as data:
        datos = data.readlines()
except FileNotFoundError:
    print("No se encontró el archivo clase.csv")
    sys.exit(1)

alto = config["alto"]
ancho = config["ancho"]
max_iter = config["max_iter"]

img = Image.new("L", (ancho, alto))

datos.pop(0)

for i, dato in enumerate(datos, start=2):
    dato = dato.strip()
    if not dato:
        continue

    try:
        fila, columna, iteraciones = map(int, dato.split(","))
    except ValueError:
        print(f"El archivo clase.csv está mal formado en la línea {i}: '{dato}'")
        sys.exit(1)

    brillo = 0 if iteraciones == max_iter else int((iteraciones / max_iter) * 255)

    try:
        img.putpixel((columna, fila), brillo)
    except IndexError:
        print(
            f"El archivo clase.csv no es consistente con el ancho/alto de "
            f"config12.txt (fila={fila}, columna={columna} fuera de rango "
            f"para una imagen de {ancho}x{alto})"
        )
        sys.exit(1)

img.save("mandelbrot.png")

print("DONE")