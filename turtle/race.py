import turtle
import time
import random

colors = ["pink", "black","yellow","orange"]
y_positions = [200, 100, 0, -100]
turtles = []

for i in range(4):
    t = turtle.Turtle()
    t.fillcolor(colors[i])
    t.shape("turtle")
    t.turtlesize(3)
    t.penup()
    t.goto(-300, y_positions[i])
    turtles.append(t)

distance = 300
finish = False

while not finish:
    for t in turtles:
        step = random.randrange(1,10)
        t.forward(step)
        if(t.xcor()>=distance):
            finish = True
            turtle.penup()
            turtle.turtlesize(3)
            turtle.hideturtle()
            turtle.color(t.color()[1])
            turtle.goto(0,300)
            turtle.write(f"{t.color()[1]} turtle wins the reace !",align='center',font=("Courier", 16, "italic"))
    
turtle.done()