import random
from turtle import Turtle
tom=Turtle()
colors=["red","blue","green","orange","purple","yellow","cyan", "magenta",
        "brown", "pink","gray", "black"]
for i in range(3,7):  #3,4,5,6,7,8,9
    angle=360/i
    tom.color(random.choice(colors))
    for j in range(i):
        tom.forward(100)
        tom.right(angle)
tom.screen.mainloop()


    


    