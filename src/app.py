def pedir_nota(mensaje):
    while True:
        texto = input(mensaje).replace(",", ".")
        try:
            nota = float(texto)
        except ValueError:
            print("  Eso no es un numero. Intenta de nuevo.")
            continue
        if 0.0 <= nota <= 5.0:
            return nota
        print("  La nota debe estar entre 0.0 y 5.0.")


def calcular_definitiva(c1, c2, c3):
    return round(c1 * 0.30 + c2 * 0.30 + c3 * 0.40, 2)


def opcion_definitiva():
    c1 = pedir_nota("Nota Corte 1 (30%): ")
    c2 = pedir_nota("Nota Corte 2 (30%): ")
    c3 = pedir_nota("Nota Corte 3 (40%): ")
    final = calcular_definitiva(c1, c2, c3)
    if final >= 3.0:
        print(f"\nTu nota definitiva es {final} -> Aprobado!")
    else:
        print(f"\nTu nota definitiva es {final} -> A reforzar")


def main():
    print("=== Calculadora Universitaria Open Source ===")
    while True:
        print("\n1. Calcular nota definitiva")
        print("3. Salir")
        opcion = input("Elige una opcion: ").strip()

        if opcion == "1":
            opcion_definitiva()
        elif opcion == "3":
            print("Hasta luego!")
            break
        else:
            print("Opcion no valida, elige 1 o 3.")


if __name__ == "__main__":
    main()
