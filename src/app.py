def calcular_definitiva(c1, c2, c3):
    return round(c1 * 0.30 + c2 * 0.30 + c3 * 0.40, 2)


c1 = float(input("Nota Corte 1 (30%): "))
c2 = float(input("Nota Corte 2 (30%): "))
c3 = float(input("Nota Corte 3 (40%): "))
print("Tu nota definitiva es", calcular_definitiva(c1, c2, c3))
