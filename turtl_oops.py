import turtle
class Square:
    def __init__(self, size):
        self.size = size
        self.t = turtle.Turtle()
    def draw(self):
        for i in range(4):
            self.t.forward(self.size)
            self.t.right(90)
s = Square(100)
s.draw()
turtle.done()