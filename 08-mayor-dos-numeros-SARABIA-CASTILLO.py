# 8. El mayor de dos numeros
def mayor(a, b):
    if a > b:
        return a
    else:
        return b

num1 = int(input("Primer numero: "))
num2 = int(input("Segundo numero: "))
resultado = mayor(num1, num2)
print("El mayor es:", resultado)
