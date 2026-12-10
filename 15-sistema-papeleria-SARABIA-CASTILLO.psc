// 15. Sistema modular de la papeleria
Funcion subtotal <- CalcularSubtotal(precio, cantidad)
    Definir subtotal Como Real
    subtotal <- precio * cantidad
FinFuncion

SubProceso MostrarBienvenida
    Escribir "Bienvenido a la papeleria"
    Escribir "Registro de ventas"
FinSubProceso

SubProceso MostrarDespedida
    Escribir "Gracias por su compra"
FinSubProceso

Algoritmo VentaPapeleria
    Definir producto Como Caracter
    Definir precio, total Como Real
    Definir cantidad Como Entero
    MostrarBienvenida
    Escribir "Ingrese el nombre del producto:"
    Leer producto
    Escribir "Ingrese el precio:"
    Leer precio
    Escribir "Ingrese la cantidad:"
    Leer cantidad
    total <- CalcularSubtotal(precio, cantidad)
    Escribir "El subtotal es: $", total
    MostrarDespedida
FinAlgoritmo
