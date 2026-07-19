# INPUT

usuarios = {
    'jperez': {
        'password': '1234',
        'rol': 'student',
        'name': 'Juan Pérez'
    },
    'dromo': {
        'password': '1234',
        'rol': 'student',
        'name': 'Daniela Romo'
    },
    'mjuarez': {
        'password': '1234',
        'rol': 'student',
        'name': 'Mauricio Juárez'
    },
    'mlopez': {
        'password': '1234',
        'rol': 'student',
        'name': 'María López'
    },
    'euc': {
        'password': '1234',
        'rol': 'student',
        'name': 'Ernesto Uc'
    },
    'cbalam': {
        'password': '1234',
        'rol': 'student',
        'name': 'Carlos Balam'
    },
    'jpedrozo': {
        'password': '1234',
        'rol': 'professor',
        'name': 'Jorge Pedrozo'
    },
    'dgamboa': {
        'password': '1234',
        'rol': 'coordinator',
        'name': 'Didier Gamboa'
    }
}

materias = (
    "Discrete Mathematics",
    "Programming",
    "English II",
    "Differential Calculus",
    "Probability and Statistics",
    "Computer and Server Architecture",
    "Socio-Emotional Skills and Conflict Management"
)

notas = {
    'jperez': {
        'Discrete Mathematics': 8.5,
        'Programming': 9.2,
        'English II': 9.0,
        'Differential Calculus': 7.8,
        'Probability and Statistics': 8.3,
        'Computer and Server Architecture': 6.8,
        'Socio-Emotional Skills and Conflict Management': 9.5
    },
    'dromo': {
        'Discrete Mathematics': 9.0,
        'Programming': 6.7,
        'English II': 9.4,
        'Differential Calculus': 6.2,
        'Probability and Statistics': 9.1,
        'Computer and Server Architecture': 6.5,
        'Socio-Emotional Skills and Conflict Management': 9.8
    },
    'mjuarez': {
        'Discrete Mathematics': 7.5,
        'Programming': 8.0,
        'English II': 8.5,
        'Differential Calculus': 7.0,
        'Probability and Statistics': 7.8,
        'Computer and Server Architecture': 6.2,
        'Socio-Emotional Skills and Conflict Management': 8.9
    },
    'mlopez': {
        'Discrete Mathematics': 9.5,
        'Programming': 9.8,
        'English II': 9.2,
        'Differential Calculus': 9.0,
        'Probability and Statistics': 9.6,
        'Computer and Server Architecture': 9.4,
        'Socio-Emotional Skills and Conflict Management': 10.0
    },
    'euc': {
        'Discrete Mathematics': 8.2,
        'Programming': 6.9,
        'English II': 8.8,
        'Differential Calculus': 6.0,
        'Probability and Statistics': 6.4,
        'Computer and Server Architecture': 8.1,
        'Socio-Emotional Skills and Conflict Management': 9.0
    },
    'cbalam': {
        'Discrete Mathematics': 8.8,
        'Programming': 9.0,
        'English II': 8.5,
        'Differential Calculus': 6.6,
        'Probability and Statistics': 8.9,
        'Computer and Server Architecture': 8.7,
        'Socio-Emotional Skills and Conflict Management': 9.2
    }
}

# LOGIN

while True:
    usuario = input("Ingrese el usuario: ")
    contraseña = input("Ingrese la contraseña: ")

    if usuario in usuarios and usuarios[usuario]["password"] == contraseña:
        print("\nBienvenido", usuarios[usuario]["name"])
        break

    print("Usuario y/o contraseña incorrectos")

rol = usuarios[usuario]["rol"]

# ROL ESTUDIANTE

if rol == "student":

    print("\nBoleta de:", usuarios[usuario]["name"])

    aprobadas = set()

    for materia in materias:
        calificacion = notas[usuario][materia]
        print(materia, ":", calificacion)

        if calificacion >= 8:
            aprobadas.add(materia)

    pendientes = set(materias) - aprobadas

    print("\nMaterias aprobadas:", aprobadas)
    print("Materias pendientes:", pendientes)


# ROL PROFESOR

# ROL PROFESOR

elif rol == "professor":

    print("\nLista de alumnos:")

    for alumno in usuarios:
        if usuarios[alumno]["rol"] == "student":
            print(alumno, "-", usuarios[alumno]["name"])

    try:
        alumno = input("\nIngrese el usuario del alumno: ")

        # Provoca KeyError si el alumno no existe
        notas[alumno]

        print("\nMaterias:")
        for materia in materias:
            print("-", materia)

        materia = input("\nIngrese la materia: ")

        # Provoca KeyError si la materia no existe
        notas[alumno][materia]

        while True:

            try:
                nueva_calificacion = float(input("Ingrese la nueva calificación: "))

                if nueva_calificacion < 0 or nueva_calificacion > 10:
                    print("La calificación debe estar entre 0 y 10.")
                    continue

            except ValueError:
                print("La calificación debe ser un número.")
                continue

            print("\nLa nueva calificación será:", nueva_calificacion)

            confirmar = input("¿Desea guardarla? (s/n): ")

            if confirmar.lower() == "s":
                notas[alumno][materia] = nueva_calificacion
                print("Calificación actualizada correctamente.")
                break

            elif confirmar.lower() == "n":
                print("Ingrese nuevamente la calificación.")

            else:
                print("Opción no válida.")

    except KeyError as e:
        if str(e).strip("'") == alumno:
            print("Ese usuario no existe.")
        else:
            print("Esa materia no existe.")

    

# ROL COORDINADOR (ARREGLADO)

elif rol == "coordinator":

    print("\n========== REPORTE DEL COORDINADOR ==========")

    # PROFESORES
    print("\nPROFESORES")
    print("-" * 40)
    print("{:<15}{}".format("Usuario", "Nombre"))
    print("-" * 40)

    for persona in usuarios:
        if usuarios[persona]["rol"] == "professor":
            print("{:<15}{}".format(persona, usuarios[persona]["name"]))

    # MATERIAS
    print("\nMATERIAS")
    print("-" * 40)

    for i, materia in enumerate(materias, start=1):
        print("{:<3}{}".format(i, materia))

    # CALIFICACIONES
    print("\nCALIFICACIONES DE LOS ALUMNOS")
    print("-" * 100)

    encabezado = "{:<12}".format("Alumno")
    for materia in materias:
        encabezado += "{:<12}".format(materia[:10])

    print(encabezado)
    print("-" * 100)

    for alumno in notas:
        fila = "{:<12}".format(usuarios[alumno]["name"])

        for materia in materias:
            fila += "{:<12}".format(notas[alumno][materia])

        print(fila)