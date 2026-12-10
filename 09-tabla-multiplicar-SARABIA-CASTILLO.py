# 9. Tabla de multiplicar
def tabla_multiplicar(numero):
    for i in range(1, 11):
        print(numero, "x", i, "=", numero * i)

num = int(input("Escribe un numero: "))
tabla_multiplicar(num)
