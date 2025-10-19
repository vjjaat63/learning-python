import turtle
import random

dot = turtle.Turtle()
t = turtle.Turtle()
dot.penup()
t.turtlesize(1)
t.shape('turtle')
t.color('white')
turtle.bgcolor('black')
t.penup()

def move():
    w,l,_ = t.turtlesize()
    x = random.randrange(-300,300)
    y = random.randrange(-300,300)
    dot.goto(x,y)
    dot.dot(15,'white')
    t.seth(t.towards(x,y))
    t.goto(x,y)
    dot.dot(15,'black')
    t.turtlesize(w+1,l+1)
    turtle.ontimer(move,1000)
    
turtle.onkeypress(move,'Right')
turtle.listen()

turtle.done()