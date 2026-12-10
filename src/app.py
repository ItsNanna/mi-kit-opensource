def calcular_definitiva(c1, c2, c3):
    return round(c1 * 0.30 + c2 * 0.30 + c3 * 0.40, 2)


def opcion_definitiva():
    c1 = float(input("Nota Corte 1 (30%): "))
    c2 = float(input("Nota Corte 2 (30%): "))
    c3 = float(input("Nota Corte 3 (40%): "))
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
