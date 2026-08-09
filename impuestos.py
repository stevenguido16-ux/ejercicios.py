def pedir_edad():
    while True:
        try:
            edad = int(input("Edad: "))

            if edad < 0:
                print("La edad no puede ser negativa.")
                continue

            return edad

        except ValueError:
            print("Debe ingresar un número entero válido.")


def pedir_ingresos():
    while True:
        try:
            ingresos = float(input("Ingresos mensuales (C$): "))

            if ingresos < 0:
                print("Los ingresos no pueden ser negativos.")
                continue

            return ingresos

        except ValueError:
            print("Debe ingresar un número válido.")


def main():
    try:
        edad = pedir_edad()
        ingresos = pedir_ingresos()

        if edad >= 17 and ingresos >= 1000:
            print("Debe tributar")
        else:
            print("No debe tributar")

    finally:
        print("Programa finalizado.")


if __name__ == "__main__":
    main()