import turtle
import time

t = turtle.Turtle()
t.speed(0)
t.penup()
t.goto(-200,-200)
t.pendown()
for i in range(12):
    t.forward(120)
    t.stamp()
    # time.sleep(1)
    t.left(30)
    
for i in range(36):
    t.undo()
turtle.done()