def convertidor_hora_min(hora):
    return hora * 60

def convertidor_min_hora(min):
    return min // 60

def parsear_hora(hora_input):
    partes = hora_input.split(":")
    return int(partes[0]), int(partes[1])

while True:
    print("\nEscoja una opción de las 3 que hay:")
    print("Opción 1: Calcular qué hora será tras sumar minutos/horas")
    print("Opción 2: Sumar dos cantidades de minutos")
    print("Opción 3: Salir :)")

    opcion = input("Introduce el número de opción: ")
    match opcion:
        case "1":
            print("Has elegido la opción 1.")
            hora_input = input("Introduzca la hora en formato hh:mm: ")
            hora_ini, mins_ini = parsear_hora(hora_input)

            opcion_sumar = int(input("¿Vas a sumar horas o minutos? (1 = minutos, 2 = horas): "))
            if opcion_sumar == 1:
                minutos_sumar = int(input("Perfecto, introduzca los minutos a sumar: "))
                total_mins = mins_ini + minutos_sumar
                hora_ini += convertidor_min_hora(total_mins)
                mins_ini = total_mins % 60
            elif opcion_sumar == 2:
                horas_sumar = int(input("Perfecto, introduzca las horas a sumar: "))
                hora_ini += horas_sumar
            else:
                print("Error, opción inválida.")

            hora_ini = hora_ini % 24
            hora_calculada = f"{hora_ini:02d}:{mins_ini:02d}"
            print(f"La hora calculada es: {hora_calculada}")

        case "2":
            print("Has elegido la opción 2.")
            mins1 = int(input("Introduzca los primeros minutos: "))
            mins2 = int(input("Introduzca los siguientes minutos: "))
            total = mins1 + mins2
            horas_aux = convertidor_min_hora(total)
            mins_resto = total % 60
            print(f"El resultado de la suma es: {horas_aux}h y {mins_resto}m")

        case "3":
            print("¡Hasta luego!")
            break

        case _:
            print("Opción no válida.")