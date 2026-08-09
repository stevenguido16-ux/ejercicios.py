def acceso():
    clave_correcta = "Python2026"
    oportunidades = 3

    while oportunidades > 0:
        clave_ingresada = input("Introduzca la contraseña: ")

        if clave_ingresada.strip() == "":
            print("No puede dejar la contraseña vacía.")
            continue

        if clave_ingresada == clave_correcta:
            print("Acceso permitido.")
            return

        oportunidades -= 1
        print("Contraseña incorrecta.")

        if oportunidades > 0:
            print("Intentos restantes:", oportunidades)

    print("Acceso denegado.")


acceso()