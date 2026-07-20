import random
import stddraw
from color import Color


# Función que dibuja las barras correspondientes a la lista de números
def draw_bars(numbers, selected=()):
    stddraw.clear()  # Limpia la ventana antes de volver a dibujar

    n = len(numbers)
    bar_width = 10.0 / n  # Calcula el ancho de cada barra

    for i, number in enumerate(numbers):
        # Calcula la posición horizontal de la barra
        x = i * bar_width + bar_width / 2

        # Cambia el color si la barra está siendo comparada
        bar_color = Color(255, 90, 90) if i in selected else Color(70, 130, 220)

        stddraw.setPenColor(bar_color)

        # Dibuja la barra con la altura correspondiente al valor
        stddraw.filledRectangle(x - bar_width / 2, 0, bar_width * 0.9, number)

    # Muestra el dibujo y espera medio segundo
    stddraw.show(500)


# =======================
# BUBBLE SORT
# =======================

# Ordena la lista utilizando Bubble Sort
def bubble_sort(numbers):
    n = len(numbers)

    # Recorre la lista varias veces
    for sweep in range(n):
        for pair in range(0, n - 1 - sweep):

            # Intercambia dos elementos si están en el orden incorrecto
            if numbers[pair] > numbers[pair + 1]:
                numbers[pair], numbers[pair + 1] = numbers[pair + 1], numbers[pair]


# Bubble Sort con animación
def bubble_sort_animated(numbers):
    # Configura la escala de la ventana
    stddraw.setXscale(-0.1, 10)
    stddraw.setYscale(-0.5, max(numbers) + 1)

    n = len(numbers)

    for sweep in range(n):
        swapped = False  # Indica si hubo intercambios

        for pair in range(0, n - 1 - sweep):

            # Resalta las barras que se están comparando
            draw_bars(numbers, selected=(pair, pair + 1))

            if numbers[pair] > numbers[pair + 1]:
                # Intercambia los elementos
                numbers[pair], numbers[pair + 1] = numbers[pair + 1], numbers[pair]
                swapped = True

            # Muestra el resultado después de comparar
            draw_bars(numbers, selected=(pair, pair + 1))

        # Si no hubo intercambios, la lista ya está ordenada
        if not swapped:
            break

    # Dibuja el resultado final
    draw_bars(numbers)
    stddraw.show()


# =======================
# INSERTION SORT
# =======================

# Ordena la lista utilizando Insertion Sort
def insertion_sort(numbers):
    n = len(numbers)

    # Comienza desde el segundo elemento
    for i in range(1, n):

        key = numbers[i]      # Elemento que se insertará
        j = i - 1

        # Desplaza hacia la derecha los elementos mayores que key
        while j >= 0 and numbers[j] > key:
            numbers[j + 1] = numbers[j]
            j -= 1

            # Coloca key en su posición correcta
            numbers[j + 1] = key


# Insertion Sort con animación
def insertion_sort_animated(numbers):
    # Configura la escala de la ventana
    stddraw.setXscale(-0.1, 10)
    stddraw.setYscale(-0.5, max(numbers) + 1)

    n = len(numbers)

    for i in range(1, n):

        key = numbers[i]
        j = i - 1

        while j >= 0 and numbers[j] > key:

            # Resalta la posición donde ocurre el movimiento
            draw_bars(numbers, selected=(j + 1,))

            # Desplaza el elemento una posición a la derecha
            numbers[j + 1] = numbers[j]
            j -= 1

            # Inserta el elemento en la posición correcta
            numbers[j + 1] = key

            # Muestra la lista actualizada
            draw_bars(numbers, selected=(j + 1,))

    # Dibuja la lista ordenada
    draw_bars(numbers)
    stddraw.show()


# =======================
# SELECTION SORT
# =======================

# Ordena la lista utilizando Selection Sort
def selection_sort(numbers):
    n = len(numbers)

    # Recorre cada posición de la lista
    for i in range(n):

        min_index = i  # Supone que el mínimo está en la posición actual

        # Busca el elemento más pequeño del resto de la lista
        for j in range(i + 1, n):
            if numbers[j] < numbers[min_index]:
                min_index = j

        # Intercambia el mínimo encontrado con la posición actual
        numbers[i], numbers[min_index] = numbers[min_index], numbers[i]


# Selection Sort con animación
def selection_sort_animated(numbers):
    # Configura la escala de la ventana
    stddraw.setXscale(-0.1, 10)
    stddraw.setYscale(-0.5, max(numbers) + 1)

    n = len(numbers)

    for i in range(n):

        min_index = i

        for j in range(i + 1, n):

            # Resalta el elemento actual y el que se está comparando
            draw_bars(numbers, selected=(i, j))

            if numbers[j] < numbers[min_index]:
                min_index = j

        # Coloca el elemento más pequeño en su posición
        numbers[i], numbers[min_index] = numbers[min_index], numbers[i]

        # Muestra el intercambio realizado
        draw_bars(numbers, selected=(i, j))

    # Dibuja el resultado final
    draw_bars(numbers)
    stddraw.show()


# =======================
# PROGRAMA PRINCIPAL
# =======================

# Genera una lista de 10 números aleatorios entre 1 y 100
numbers = [random.randint(1, 100) for _ in range(10)]

# Muestra la lista antes de ordenar
print(f"before bubble sort: {numbers}")

# Descomenta el algoritmo que quieras ejecutar

# bubble_sort(numbers)
# bubble_sort_animated(numbers)

# insertion_sort(numbers)
insertion_sort_animated(numbers)

# selection_sort(numbers)
# selection_sort_animated(numbers)

# Muestra la lista después de ordenar
print(f"after bubble sort: {numbers}")