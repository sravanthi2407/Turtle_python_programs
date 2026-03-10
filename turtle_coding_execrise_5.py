import random
from turtle import Turtle,Screen
import turtle
tom = Turtle()
turtle.colormode(255)
s1 = Screen()
tom.speed("fastest")
print(s1.screensize())
color_list= [(202, 164, 110), (149, 75, 50), (222, 201, 136), (53, 93, 123),
             (170, 154, 41), (138, 31, 20), (134, 163, 184), (197, 92, 73), 
             (47, 121, 86), (73, 43, 35)]
for _ in range(500):
    tom.pencolor(random.choice(color_list))
    tom.penup()
    tom.goto(random.randint(-300,300), random.randint(-300,300))
    tom.dot(30)
    tom.pendown()
s1.exitonclick()