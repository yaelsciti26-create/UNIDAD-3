// 14. Calculadora modular
Funcion suma <- Sumar(a, b)
    suma <- a + b
FinFuncion

Funcion producto <- Multiplicar(a, b)
    producto <- a * b
FinFuncion

SubProceso MostrarResultados(suma, producto)
    Escribir "La suma es: ", suma
    Escribir "El producto es: ", producto
FinSubProceso

Algoritmo Calculadora
    Definir num1, num2, suma, producto Como Entero
    Escribir "Escribe el primer numero: "
    Leer num1
    Escribir "Escribe el segundo numero: "
    Leer num2
    suma <- Sumar(num1, num2)
    producto <- Multiplicar(num1, num2)
    MostrarResultados(suma, producto)
FinAlgoritmo
