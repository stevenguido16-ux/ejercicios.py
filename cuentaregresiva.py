def cuenta_regresiva():
    try:
        inicio = int(input("Ingrese el número inicial: "))

        if inicio <= 0:
            print("Debe ingresar un número mayor que cero.")
            return

        if inicio > 10000:
            print("El número no puede ser mayor que 10000.")
            return

        contador = inicio

        while contador >= 0:
            print(contador)
            contador -= 1

        print("Fin de la cuenta regresiva.")

    except ValueError:
        print("Debe ingresar un número entero válido.")


cuenta_regresiva()