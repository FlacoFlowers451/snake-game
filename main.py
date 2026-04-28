from turtle import *
import time
from Snake import Snake #This organizes the funcions of our snake.
from Food import Food #This is about the behavior of the food
from Scoreboard import Scoreboard #This manages the points of the game
from Wall import Wall #This creates a Wall around the playable area to guide the player.

screen = Screen()
screen.colormode(255)
screen.register_shape("snake_head", ((-10, -10), (0, 15), (10, -10)))
screen.setup(width=700, height=750)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)
speed = 0.1 #This sets the game at the normal speed

scoreboard = Scoreboard()

wall=Wall()

food= Food()

snake = Snake()

screen.listen()
screen.onkey(snake.up,"Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.left,"Left")
screen.onkey(snake.right,"Right")

game_over = False

#Updating the screen is necessary, without it the screen would look weird when the snake moves.
while game_over == False:
    screen.update()
    time.sleep(speed)
    snake.move()

    #This part is about the collision of the snake and the food
    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend()
        scoreboard.increase_score()
        if speed > 0.01:
            speed -= 0.005 # This makes that everytime we make a point, the difficulty increases but not impossible.

    #This part detects collision with the wall.
    if snake.head.xcor() > 290 or snake.head.ycor() > 290 or snake.head.xcor() < -290 or snake.head.ycor() < -290:
        game_over = True
        scoreboard.game_over()

    #This part detects collision with the tail.
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            game_over = True
            scoreboard.game_over()

screen.exitonclick()