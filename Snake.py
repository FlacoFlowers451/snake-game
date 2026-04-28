from turtle import Turtle
# Create the tuples that tells where our snake will spawn,with its 2 additional segments.Also sets in stone the pacing of the snake.
MOVE_DISTANCE = 20
STARTING_POSITIONS= [(0, 0), (-20, 0), (-40, 0)]
UP=90
DOWN=270
LEFT=180
RIGHT=0

class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]
        self.head.shape("snake_head")
        self.head.color("#CC0000")

    # Uses the coordinates to originate the initial body of the snake
    def create_snake(self):
        for i in STARTING_POSITIONS:
            self.add_segment(i)

    def add_segment(self,position):
        newsnake = Turtle('square')
        newsnake.penup()
        newsnake.goto(position)
        self.segments.append(newsnake)
        #This changes the color of the body of the snake so it resembles a coral snake.
        if len(self.segments) % 3 == 2:
            newsnake.color("yellow")
        else:
            newsnake.color("red")

    def extend(self):
        self.add_segment(self.segments[-1].position())

    #This following block, makes the segments of the snake follow the head, generating the animation for the snake
    def move(self):
        for seg_num in range(len(self.segments)-1,0,-1):
            new_x = self.segments[seg_num-1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x,new_y)
        self.segments[0].forward(MOVE_DISTANCE)

    #This 4 blocks, turn the head of the snake, making it move as per user's input.
    #As per the Snake Game rules, the snake should not go backwards on its on path, which means that an if statement is required to stop when the player tries to do that.
    def up(self):
        if self.head.heading() != DOWN:
           self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)