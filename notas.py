def pedir_nota():
    while True:
        try:
            nota = int(input("Ingrese la nota: "))

            if 0 <= nota <= 100:
                return nota

            print("La nota debe estar entre 0 y 100.")

        except ValueError:
            print("Debe ingresar un número entero válido.")


def main():
    try:
        nota = pedir_nota()

        if nota >= 90:
            print("Excelente")
        elif nota >= 70:
            print("Bueno")
        elif nota >= 60:
            print("Regular")
        else:
            print("Reprobado")

    finally:
        print("Programa finalizado.")


if __name__ == "__main__":
    main()
