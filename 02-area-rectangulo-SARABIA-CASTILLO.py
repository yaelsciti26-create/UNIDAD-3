# 2. Area de un rectangulo
def area_rectangulo(base, altura):
    area = base * altura
    return area

base = float(input("Escribe la base: "))
altura = float(input("Escribe la altura: "))
resultado = area_rectangulo(base, altura)
print("El area es:", resultado)
