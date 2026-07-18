from turtle import Screen, Turtle
import ball
import time
from paddle import Paddle
from ball import Ball
from score import Score

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong Game")
screen.tracer(0)
r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))
ball = Ball()
score = Score()

screen.listen()
screen.onkey(r_paddle.go_up, "Up")
screen.onkey(r_paddle.go_down, "Down")
screen.onkey(l_paddle.go_up, "w")
screen.onkey(l_paddle.go_down, "s")

default_sleep = 0.1
gamee_is_on = True

# Function to stop the loop
def close_game():
    global gamee_is_on
    gamee_is_on = False

# This tells the screen to call 'close_game' when the window is closed
screen.getcanvas().winfo_toplevel().protocol("WM_DELETE_WINDOW", close_game)

while gamee_is_on:
    screen.update()
    time.sleep(default_sleep)
    ball.goto(ball.xcor() + ball.x_move, ball.ycor() + ball.y_move)

    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.y_move *= -1

#detect collision with the paddle and bounce the ball back
    if ball.xcor() >= 330 and ball.distance(r_paddle) <= 50 or ball.xcor() <= -330 and ball.distance(l_paddle) <= 50:

        ball.x_move *= -1
        default_sleep *= 0.9

 #if go out from right and left side of the screen then reset the ball to the center and change the direction of the ball
    if ball.xcor() > 400 :
        ball.goto(0, 0)
        ball.x_move *= -1

        default_sleep = 0.1
        score.l_point() 


    if ball.xcor() < -400:
        ball.goto(0, 0)
        ball.x_move *= -1

        default_sleep = 0.1         
        score.r_point()
        