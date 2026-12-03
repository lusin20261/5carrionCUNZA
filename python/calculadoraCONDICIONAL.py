
print("°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°")
print("     BIENVENIDO A LA CALCULADORA 100 REAL NO FAKE")
print("°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°") 

while True:
    print("")
    print("¿Qué operación quieres hacer?")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Potencia")
    print("6. Radicacion")
    print("7. Salir")
    print("°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°")

    opcion = input("Escoge una opción: ")

    if opcion == "1":
        num1 = input("Ingresa el primer numerito: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numerito: ")
        num2 = int(num2)
        print("La respuesta de la suma es:", num1 + num2)

    elif opcion == "2":
        num1 = input("Ingresa el primer numerito: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numerito")
        num2 = int(num2)
        print("La respuesta de la resta es:", num1 - num2)

    elif opcion == "3":
        num1 = input("Ingresa el primer numerito: ")
        num1 = int(num1)
        num2 = input ("Ingresa el segundo numerito: ")
        num2 = int(num2)
        print("La respuesta de la multiplicacion es:", num1 * num2)

    elif opcion == "4":
        num1 = input("Ingresa el primer numerito: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numerito: ")
        num2 = int(num2)
        print("La respuesta de la division es:", num1 / num2)

    elif opcion == "5":
        num1 = input("Ingresa el primer numerito: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numerito: ")
        num2 = int(num2)
        print("La respuesta de la potencia es:", num1 **num2)

    elif opcion == "6":
        num1 = input("Ingresa el primer numerito: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numerito: ")
        num2 = int(num2)
        print("La respuesta de la radicacion es:", num1 ** (1 / num2))

    elif opcion == "7":
        print("Papoi te agradece por usar la calculadora")
        break

    else:
        print("Opcion incorrecta, arreglese su cerebrito.")



print("°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°")
print("                  Bye Bye")
print("°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°")