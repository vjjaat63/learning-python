import turtle
import time

t = turtle.Turtle()
t.turtlesize(3)
t.pensize(3)
# t.color("blue","yellow")  # line, turtle object
t.pencolor("blue")
t.fillcolor("yellow")
t.begin_fill()
for i in range(4):
    t.forward(200)
    t.left(90)
    # time.sleep(1)


t.end_fill()

turtle.done()