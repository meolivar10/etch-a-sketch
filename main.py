from turtle import Turtle, Screen

tim = Turtle()
screen = Screen()

def move_forward():
    tim.forward(5)

def move_backward():
    tim.backward(5)

def move_counter_clockwise():
    tim.left(5)
    #alternate solution
    # new_heading = tim.heading() + 10
    # tim.setheading(new_heading)

def move_clockwise():
    tim.right(5)
    # alternate solution
    # new_heading = tim.heading() - 10
    # tim.setheading(new_heading)

def clear():
    tim.reset()

screen.listen()

screen.onkey(key="w", fun=move_forward)
screen.onkey(key="s", fun=move_backward)
screen.onkey(key="a", fun=move_counter_clockwise)
screen.onkey(key="d", fun=move_clockwise)
screen.onkey(key="c", fun=clear)

screen.exitonclick()