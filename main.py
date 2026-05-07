from circunferencia import Circunferencia
from rectangulo import Rectangulo
from cuadrado import Cuadrado


def sumar_areas(figuras_geometricas):
    suma_areas = 0

    for figura in figuras_geometricas:
        suma_areas += figura.area()

    return suma_areas


def sumar_perimetros(figuras_geometricas):
    suma_perimetros = 0

    for figura in figuras_geometricas:
        suma_perimetros += figura.perimetro()

    return suma_perimetros


cuadrado = Cuadrado(6, "Azul")
rectangulo = Rectangulo(alto=12, ancho=14, color="Verde")
circunferencia = Circunferencia(5, "Purple")


figuras = [cuadrado, rectangulo, circunferencia]

print("----- RESULTADOS -----")
print(f"La suma del area es: {sumar_areas(figuras)}")
print(f"La suma del perimetro es: {sumar_perimetros(figuras)}")
print(f"Cantidad de figuras: {len(figuras)}")
