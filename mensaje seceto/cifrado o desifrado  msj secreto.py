ALFABETO = (
    'abcdefghijklmnopqrstuvwxyz'
    'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    '0123456789'
    '!"#$%&.,:;'
)


def cesar(frase, desplazamiento, descifrar=False):
    """Cifra o descifra una frase con el cifrado César sobre ALFABETO."""
    if descifrar:
        desplazamiento = -desplazamiento
    mensaje = ""
    for c in frase:
        if c in ALFABETO:
            nueva_pos = (ALFABETO.index(c) + desplazamiento) % len(ALFABETO)
            mensaje += ALFABETO[nueva_pos]
        else:
            mensaje += c 
    return mensaje


def pedir_desplazamiento():
    while True:
        try:
            desplazamiento = int(input("Desplazamiento (entero positivo): "))
            if desplazamiento > 0:
                return desplazamiento
            print("Debes escribir un número entero positivo")
        except ValueError:
            print("Debes escribir un número entero")


def main():
    while True:
        opcion = input("¿Qué deseas hacer? (c = cifrar, d = descifrar): ").strip().lower()
        if opcion in ("c", "d"):
            break
        print("Opción no válida. Escribe 'c' o 'd'.")

    if opcion == "c":
        frase = input("Escribe una frase: ")
        desplazamiento = pedir_desplazamiento()
        print("Mensaje cifrado:", cesar(frase, desplazamiento))
    else:
        frase = input("Escribe el mensaje cifrado: ")
        desplazamiento = pedir_desplazamiento()
        print("Mensaje descifrado:", cesar(frase, desplazamiento, descifrar=True))


if __name__ == "__main__":
    main()
    # Comprueba que el dato ingresado sea valido