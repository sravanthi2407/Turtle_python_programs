from turtle import Turtle,Screen
tom = Turtle()
s1 = Screen()
tom.speed(50)
tom.color("red","yellow")
tom.begin_fill()
while True:
  tom.forward(700)
  tom.left(170)
  if tom.heading() == 0:
    break
tom.end_fill()
s1.exitonclick()

