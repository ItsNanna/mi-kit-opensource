# Calculadora de Notas Universitarias - Proyecto Open Source
# Calcula la nota definitiva de los 3 cortes (30%, 30%, 40%)

NOTA_MINIMA = 3.0  # nota para aprobar


def pedir_nota(mensaje):
    """Pide una nota y repite hasta que sea un numero entre 0.0 y 5.0."""
    while True:
        texto = input(mensaje).replace(",", ".")  # acepta 3,5 o 3.5
        try:
            nota = float(texto)
        except ValueError:
            print("  Eso no es un numero. Intenta de nuevo.")
            continue
        if 0.0 <= nota <= 5.0:
            return nota
        print("  La nota debe estar entre 0.0 y 5.0.")


def calcular_definitiva(c1, c2, c3):
    """Nota final con los porcentajes de cada corte."""
    return round(c1 * 0.30 + c2 * 0.30 + c3 * 0.40, 2)


def nota_necesaria(c1, c2):
    """Cuanto se necesita en el corte 3 para llegar a 3.0."""
    return round((NOTA_MINIMA - c1 * 0.30 - c2 * 0.30) / 0.40, 2)


def opcion_definitiva():
    c1 = pedir_nota("Nota Corte 1 (30%): ")
    c2 = pedir_nota("Nota Corte 2 (30%): ")
    c3 = pedir_nota("Nota Corte 3 (40%): ")
    final = calcular_definitiva(c1, c2, c3)
    if final >= NOTA_MINIMA:
        print(f"\nTu nota definitiva es {final} -> Aprobado!")
    else:
        print(f"\nTu nota definitiva es {final} -> A reforzar")


def opcion_cuanto_necesito():
    c1 = pedir_nota("Nota Corte 1 (30%): ")
    c2 = pedir_nota("Nota Corte 2 (30%): ")
    necesita = nota_necesaria(c1, c2)
    if necesita <= 0:
        print("\nYa pasaste la materia, sin importar el corte 3.")
    elif necesita > 5.0:
        print(f"\nNecesitarias {necesita} en el corte 3. Ya no alcanza :(")
    else:
        print(f"\nNecesitas sacar minimo {necesita} en el corte 3.")


def main():
    print("=== Calculadora Universitaria Open Source ===")
    while True:
        print("\n1. Calcular nota definitiva")
        print("2. Cuanto necesito en el corte 3")
        print("3. Salir")
        opcion = input("Elige una opcion: ").strip()

        if opcion == "1":
            opcion_definitiva()
        elif opcion == "2":
            opcion_cuanto_necesito()
        elif opcion == "3":
            print("Hasta luego!")
            break
        else:
            print("Opcion no valida, elige 1, 2 o 3.")


if __name__ == "__main__":
    main()
# asjhashjas