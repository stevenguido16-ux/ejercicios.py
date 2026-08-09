def cajero():
    saldo_actual = 5000

    try:
        cantidad = float(input("¿Cuánto desea retirar?: "))

        if cantidad <= 0:
            print("El retiro debe ser mayor que cero.")
        elif cantidad > saldo_actual:
            print("No tiene fondos suficientes.")
        else:
            saldo_actual -= cantidad
            print("Retiro realizado correctamente.")
            print("Saldo restante: C$", saldo_actual)

    except ValueError:
        print("Debe introducir una cantidad válida.")

    finally:
        print("Operación finalizada.")


cajero()