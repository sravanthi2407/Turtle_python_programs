import random
from turtle import Turtle,Screen
import turtle
turtle.colormode(255)
tom = Turtle()
tom.speed("fastest")
s1 = Screen()
while True:
    r = random.randint(0,255)
    g = random.randint(0,255)   
    b = random.randint(0,255)
    tom.pencolor((r,g,b))
    tom.circle(170)
    tom.left(5)
    if tom.heading() == 0:
        break
s1.exitonclick()
