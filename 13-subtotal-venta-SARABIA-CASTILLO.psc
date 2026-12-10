// 13. Funcion subtotal
Funcion subtotal <- CalcularSubtotal(precio, cantidad)
    subtotal <- precio * cantidad
FinFuncion

Algoritmo SubtotalVenta
    Definir precio, subtotal Como Real
    Definir cantidad Como Entero
    Escribir "Precio del producto: "
    Leer precio
    Escribir "Cantidad: "
    Leer cantidad
    subtotal <- CalcularSubtotal(precio, cantidad)
    Escribir "El subtotal es: ", subtotal
FinAlgoritmo
