# INPUT
verbo = input("Ingrese un verbo en infinitivo: ") #Se le pide al usuario un verbo

# PROCESS

# Lista de pronombres
pronombres = ["yo", "tú", "él", "nosotros", "vosotros", "ellos"]

# Diccionario con las terminaciones según el tipo de verbo
terminaciones = {
    "ar": ["o", "as", "a", "amos", "áis", "an"],
    "er": ["o", "es", "e", "emos", "éis", "en"],
    "ir": ["o", "es", "e", "imos", "ís", "en"]
}

# Obtener la raíz del verbo (todo excepto las últimas dos letras)
raiz = verbo[:-2]

# Obtener la terminación del verbo (las últimas dos letras)
tipo_verbo = verbo[-2:]

# Buscar las terminaciones correspondientes
lista_terminaciones = terminaciones[tipo_verbo]

# OUTPUT
#Muestra al usuario el verbo y sus conjugaciones
for indice, pronombre in enumerate(pronombres):
    terminacion = lista_terminaciones[indice]
    print(f"{pronombre} {raiz}{terminacion}")