import turtle
import time

t1 = turtle.Turtle()
t2 = turtle.Turtle()
s = turtle.Screen()

t1.color("white")
t2.color("white")
t1.hideturtle()
t2.hideturtle()
s.bgcolor("black")
t1.fillcolor("yellow")
t2.fillcolor("orange")
t1.begin_fill()
t2.begin_fill()
for i in range(4):
    time.sleep(1)
    if(i==0 or i==3):
        t1.backward(50)
        t1.right(60)
        t2.forward(50)
        t2.left(60)
    else:
        t1.backward(100)
        t1.right(60)
        t2.forward(100)
        t2.left(60)

t1.end_fill()
t2.end_fill()
turtle.done()