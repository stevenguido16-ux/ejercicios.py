def pedir_numero(etiqueta):
    while True:
        try:
            return float(input(f"{etiqueta}: "))
        except ValueError:
            print("Debe ingresar un número válido.")


def main():
    try:
        a = pedir_numero("Número 1")
        b = pedir_numero("Número 2")
        c = pedir_numero("Número 3")

        if a > b and a > c:
            mayor = a
        elif b > c:
            mayor = b
        else:
            mayor = c

        print("Mayor:", mayor)

    finally:
        print("Programa finalizado.")


if __name__ == "__main__":
    main()