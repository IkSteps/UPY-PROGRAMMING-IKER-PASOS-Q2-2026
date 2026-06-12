#INPUT

suma = 0
multiplicator = 2
moduler = 11

rol = input("Please, enter the rol: ")
rol_invertido = rol[::-1]

#PROCESS

print("Rol invertido:", rol_invertido)

for digito in rol_invertido:

    number = int(digito)

    product = number * multiplicator

    suma = suma + product

    print(number, "*", multiplicator, "=", product)

    multiplicator = multiplicator + 1

    if multiplicator > 7:
        multiplicator = 2

print("Total:", suma)

module = suma % moduler
print("Module:", module)

substraction = moduler - module
print(moduler, "-", module, "=", substraction)

verificator_number = int(rol) - substraction

#OUTPUT

print("Verificator number is:", verificator_number)