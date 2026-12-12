import os
os.system("cls" if os.name == "nt" else "clear")

import turtle
caneta = turtle.Turtle()

for i in range(4):
    caneta.forward(120)
    caneta.right(90)
turtle.done()