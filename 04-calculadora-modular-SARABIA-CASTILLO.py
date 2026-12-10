# 4. Calculadora modular
def sumar(a, b):
    return a + b

def multiplicar(a, b):
    return a * b

def mostrar_resultados(suma, producto):
    print("La suma es:", suma)
    print("El producto es:", producto)

num1 = int(input("Escribe el primer numero: "))
num2 = int(input("Escribe el segundo numero: "))
suma = sumar(num1, num2)
producto = multiplicar(num1, num2)
mostrar_resultados(suma, producto)
