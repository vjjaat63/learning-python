import turtle
import time;
t = turtle.Turtle()
s = turtle.Screen()

for i in range(6):
    t.forward(100)
    t.left(60)
    s.delay(i*10)
    

turtle.done()