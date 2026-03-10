import random
from turtle import Turtle, Screen
WIDTH, HEIGHT = 400, 400
color_list = ["red","green","pink","yellow","black","brown","blue","orange","cyan","lightyellow"]
def no_of_turtle():
    while True:
        count = input("How many Turtles you want to participate in the Race (2-10): ")
        if count.isdigit():
            count = int(count)
        else:
            print("Please enter a numeric value between 2 to 10.")
            continue
        if 2 <= count <= 10:
            return count
        else:
            print("Input is not in given range... try again!!")
turtles = no_of_turtle()
print(turtles)
s1 = Screen()
s1.setup(WIDTH, HEIGHT)
x_spacing = WIDTH // (turtles + 1)
turtle_list = []
for i in range(1, turtles + 1):
    new_turtle = Turtle()
    new_turtle.shape("turtle")
    new_turtle.left(90)
    new_turtle.color(color_list[i - 1])
    new_turtle.penup()
    new_turtle.goto(-WIDTH//2 + (i * x_spacing), -HEIGHT//2 + 10)
    turtle_list.append(new_turtle)
def race():
    is_race_on = True
    while is_race_on:
        for t in turtle_list:
            distance = random.randrange(1, 20)
            t.forward(distance)
            x, y = t.pos()
            if y >= HEIGHT//2 - 20:
                print(f"The winner is {t.pencolor()} turtle")
                is_race_on = False
                break
race()
s1.exitonclick()