# 5. Promedio de 3 calificaciones
def promedio(c1, c2, c3):
    prom = (c1 + c2 + c3) / 3
    return prom

cal1 = float(input("Primera calificacion: "))
cal2 = float(input("Segunda calificacion: "))
cal3 = float(input("Tercera calificacion: "))
resultado = promedio(cal1, cal2, cal3)
print("Tu promedio es:", resultado)
