import turtle
import time
t = turtle.Turtle()  # pen related
s = turtle.Screen() # screen related
t.fillcolor('white')
t.begin_fill()
for i in range(4):
    t.forward(100)
    time.sleep(1)  # stopping 1 sec after each line
    t.left(90)
t.end_fill()
s.bgcolor("black")
s.mainloop()