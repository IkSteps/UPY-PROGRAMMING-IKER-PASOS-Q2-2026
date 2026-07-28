def recursiva(n):
    try:
        if not isinstance(n, int):
            raise TypeError("n must be an integer.")
        if n < 0:
            raise ValueError("n cannot be negative.")

        if n == 0:
            return "Done!"

        print(n)
        return recursiva(n - 1)

    except (TypeError, ValueError) as e:
        return f"Error: {e}"


def fibonacci(n):
    try:
        if not isinstance(n, int):
            raise TypeError("n must be an integer.")
        if n < 0:
            raise ValueError("n cannot be negative.")

        if n == 0 or n == 1:
            return n

        return fibonacci(n - 1) + fibonacci(n - 2)

    except (TypeError, ValueError) as e:
        return f"Error: {e}"


def factorial(n):
    try:
        if not isinstance(n, int):
            raise TypeError("n must be an integer.")
        if n < 0:
            raise ValueError("n cannot be negative.")

        if n == 0 or n == 1:
            return 1

        return n * factorial(n - 1)

    except (TypeError, ValueError) as e:
        return f"Error: {e}"


def multiplicacion_recursiva(n, m):
    try:
        if not isinstance(n, int) or not isinstance(m, int):
            raise TypeError("Both values must be integers.")
        if m < 0:
            raise ValueError("m cannot be negative.")

        if m == 0:
            return 0

        return n + multiplicacion_recursiva(n, m - 1)

    except (TypeError, ValueError) as e:
        return f"Error: {e}"


def division_entera_recursiva(dividendo, divisor):
    try:
        if not isinstance(dividendo, int) or not isinstance(divisor, int):
            raise TypeError("Both values must be integers.")
        if divisor == 0:
            raise ZeroDivisionError("Division by zero.")
        if dividendo < 0 or divisor < 0:
            raise ValueError("Negative numbers are not allowed.")

        if dividendo < divisor:
            return 0

        return 1 + division_entera_recursiva(dividendo - divisor, divisor)

    except (TypeError, ValueError, ZeroDivisionError) as e:
        return f"Error: {e}"


def potencia_recursiva(base, exponente):
    try:
        if not isinstance(base, (int, float)):
            raise TypeError("Base must be numeric.")
        if not isinstance(exponente, int):
            raise TypeError("Exponent must be an integer.")
        if exponente < 0:
            raise ValueError("Negative exponents are not allowed.")

        if exponente == 0:
            return 1

        return base * potencia_recursiva(base, exponente - 1)

    except (TypeError, ValueError) as e:
        return f"Error: {e}"


def serie_collatz(n):
    try:
        if not isinstance(n, int):
            raise TypeError("n must be an integer.")
        if n <= 0:
            raise ValueError("n must be greater than zero.")

        if n == 1:
            print("END!")
            return 0

        if n % 2 == 0:
            print(n // 2)
            return serie_collatz(n // 2)
        else:
            print(3 * n + 1)
            return serie_collatz(3 * n + 1)

    except (TypeError, ValueError) as e:
        return f"Error: {e}"


def aplanar_json(diccionario, clave_padre='', separador='.'):
    try:
        resultado = {}

        if isinstance(diccionario, dict):
            for llave, valor in diccionario.items():
                nueva_llave = (
                    f"{clave_padre}{separador}{llave}"
                    if clave_padre else str(llave)
                )

                if isinstance(valor, dict):
                    resultado.update(
                        aplanar_json(valor, nueva_llave, separador)
                    )

                elif isinstance(valor, list):
                    for indice, elemento in enumerate(valor):
                        llave_lista = f"{nueva_llave}{separador}{indice}"

                        if isinstance(elemento, dict):
                            resultado.update(
                                aplanar_json(
                                    elemento,
                                    llave_lista,
                                    separador
                                )
                            )

                        elif isinstance(elemento, list):
                            resultado.update(
                                aplanar_json(
                                    {str(indice): elemento},
                                    nueva_llave,
                                    separador
                                )
                            )

                        else:
                            resultado[llave_lista] = elemento

                else:
                    resultado[nueva_llave] = valor

        else:
            raise TypeError("Input must be a dictionary.")

        return resultado

    except TypeError as e:
        return f"Error: {e}"


# ------------------------------
# PRUEBAS
# ------------------------------

json_prueba = {
    "a": 1,
    "b": {
        "c": 2,
        "d": {
            "e": 3
        }
    },
    "f": [1, 2, 3],
    "g": [
        {"h": 4},
        {"i": 5}
    ],
    "j": {
        "k": [6, 7, {"l": 8}]
    },
    "m": None,
    "n": True,
    "o": []
}

print(aplanar_json(json_prueba))