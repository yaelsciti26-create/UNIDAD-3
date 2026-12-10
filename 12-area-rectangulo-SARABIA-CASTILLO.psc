// 12. Funcion area de un rectangulo
Funcion area <- AreaRectangulo(base, altura)
    area <- base * altura
FinFuncion

Algoritmo Area
    Definir base, altura, resultado Como Real
    Escribir "Escribe la base: "
    Leer base
    Escribir "Escribe la altura: "
    Leer altura
    resultado <- AreaRectangulo(base, altura)
    Escribir "El area es: ", resultado
FinAlgoritmo
