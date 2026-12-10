# 10. Sistema modular de la papeleria
def mostrar_bienvenida():
    print("Bienvenido a la papeleria")
    print("Aqui puedes comprar tus utiles")

def calcular_subtotal(precio, cantidad):
    subtotal = precio * cantidad
    return subtotal

def mostrar_despedida():
    print("Gracias por tu compra")
    print("Vuelve pronto")

mostrar_bienvenida()

producto1 = input("Primer producto: ")
precio1 = float(input("Precio: "))
cantidad1 = int(input("Cantidad: "))
subtotal1 = calcular_subtotal(precio1, cantidad1)
print("Subtotal:", subtotal1)

producto2 = input("Segundo producto: ")
precio2 = float(input("Precio: "))
cantidad2 = int(input("Cantidad: "))
subtotal2 = calcular_subtotal(precio2, cantidad2)
print("Subtotal:", subtotal2)

total = subtotal1 + subtotal2
print("Total a pagar:", total)
mostrar_despedida()
