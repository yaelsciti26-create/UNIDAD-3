# 3. Subtotal de una venta
def calcular_subtotal(precio, cantidad):
    subtotal = precio * cantidad
    return subtotal

precio = float(input("Precio del producto: "))
cantidad = int(input("Cantidad: "))
total = calcular_subtotal(precio, cantidad)
print("El subtotal es:", total)
