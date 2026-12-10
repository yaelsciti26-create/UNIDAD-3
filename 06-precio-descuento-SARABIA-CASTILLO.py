# 6. Precio con descuento
def precio_con_descuento(precio, descuento):
    final = precio - (precio * descuento / 100)
    return final

precio = float(input("Precio del producto: "))
descuento = float(input("Descuento (%): "))
total = precio_con_descuento(precio, descuento)
print("El precio final es:", total)
