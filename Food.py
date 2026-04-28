from turtle import Turtle
from random import *

class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.setheading(randint(0, 360))
        self.shapesize(stretch_wid=0.8, stretch_len=0.8)
        #the standard size is too big for the collision to work properly
        self.color(randint(0,255),randint(0,255),randint(0,255))
        # Fastest speed, so it makes space for the snake to catch it.
        self.speed(0)
        self.penup()
        # Move to a random spot
        x = randint(-270, 270)
        y = randint(-270, 270)
        self.goto(x, y)

    def refresh(self):
        x = randint(-270, 270)
        y = randint(-270, 270)
        self.goto(x, y)
        self.color(randint(0, 255), randint(0, 255), randint(0, 255))
        self.setheading(randint(0, 360))