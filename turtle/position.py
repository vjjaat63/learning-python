import turtle
import time
 
t = turtle.Turtle()

for i in range(4):
    # time.sleep(1)
    t.seth(i*90)
    t.forward(100)

t.right(90)
t.penup()
t.forward(200)
t.pendown()

for i in range(6):
    # time.sleep(1)
    t.seth(i*60)
    t.forward(50)
turtle.done()