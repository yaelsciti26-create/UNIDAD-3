# 7. Convertir Celsius a Fahrenheit
def celsius_a_fahrenheit(celsius):
    fahrenheit = (celsius * 9 / 5) + 32
    return fahrenheit

grados = float(input("Grados Celsius: "))
resultado = celsius_a_fahrenheit(grados)
print("En Fahrenheit son:", resultado)
