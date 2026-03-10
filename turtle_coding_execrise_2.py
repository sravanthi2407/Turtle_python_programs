from turtle import Turtle
import random
import turtle
direction = [0,90,180,270]
turtle.colormode(255)
tom = Turtle()
tom.width(10)
tom.speed(10)
tom.shape("turtle")
for _ in range(300):
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    tom.pencolor(r,g,b)
    tom.pencolor((r,g,b))
    tom.setheading(random.choice(direction))  #0,90,180,270
    tom.forward(10)
tom.screen.mainloop()

