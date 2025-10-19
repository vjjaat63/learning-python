import turtle
import time

t = turtle.Turtle()
s = turtle.Screen()
t.color("green","yellow")
t.shape('turtle')
t.turtlesize(4)
t.speed(2)
def move(x,y):
    t.goto(x,y)

s.onclick(move)
turtle.done()