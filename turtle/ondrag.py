import turtle
import time


t = turtle.Turtle()
s = turtle.Screen()
t.penup()
t.turtlesize(3)
t.shape('turtle')
s.bgcolor('black')
t.fillcolor("white")
def move(x,y):
    t.ondrag(None)
    t.seth(t.towards(x,y))
    t.goto(x,y)
    t.ondrag(move)

t.ondrag(move)
turtle.done()