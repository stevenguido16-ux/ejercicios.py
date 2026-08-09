def contar_caracter():
    texto = input("Escriba una frase: ")

    if texto.strip() == "":
        print("La frase no puede estar vacía.")
        return

    caracter = input("¿Qué letra desea buscar?: ")

    if len(caracter) != 1 or not caracter.isalpha():
        print("Debe introducir solamente una letra.")
        return

    cantidad = 0

    for elemento in texto:
        if elemento.lower() == caracter.lower():
            cantidad += 1

    print("La letra aparece", cantidad, "vez/veces.")


contar_caracter()