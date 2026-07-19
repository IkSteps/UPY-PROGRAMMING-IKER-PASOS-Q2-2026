config = {}

# Leer archivo
try:
    archivo = open("config.txt", 'r')
    archivo.readline()  # Quita encabezados

    for linea in archivo:
        try:
            clave, valor = linea.strip().split("=")
            config[clave] = float(valor)
        except ValueError:
            print("Error: El archivo de configuración está mal formado.")
            archivo.close()
            exit()

    archivo.close()

except FileNotFoundError:
    print("Error: No se encontró el archivo config.txt")
    exit()

print(config)

# Obtener parámetros
try:
    ancho = int(str(config["ancho"]))
    alto = int(str(config["alto"]))
    max_iter = int(config["max_iter"])
except ValueError:
    print("Error: 'ancho' y 'alto' deben ser números enteros.")
    exit()
# Validar que ancho y alto sean enteros
try:
    if not ancho.is_integer() or not alto.is_integer():
        raise TypeError

    ancho = int(ancho)
    alto = int(alto)

except TypeError:
    print("Error: 'ancho' y 'alto' deben ser números enteros.")
    exit()

salida = open("mandelbrot.csv", 'w')
salida.write("row,column,iterations\n")

for fila in range(alto):
    for columna in range(ancho):

        real = config["real_min"] + (columna / ancho) * (config["real_max"] - config["real_min"])
        imag = config["imag_min"] + (fila / alto) * (config["imag_max"] - config["imag_min"])

        c = complex(real, imag)

        z = 0 + 0j
        iteraciones = 0

        while abs(z) <= 2 and iteraciones < max_iter:
            z = z * z + c
            iteraciones += 1

        salida.write(f"{fila},{columna},{iteraciones}\n")

salida.close()
print("Done")