import os
os.system("cls" if os.name == "nt" else "clear")

import turtle

caneta = turtle.Turtle()

def desenhar_poligono(lados, tamanho):
    angulo = 360 / lados
    for i in range(lados):
        caneta.forward(tamanho)
        caneta.right(angulo)

desenhar_poligono(5, 100)
turtle.done()
