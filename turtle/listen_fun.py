import turtle


turtle.turtlesize(5)
turtle.shape('turtle')
turtle.bgcolor('black')
turtle.color('white')

def turn_right():
    turtle.seth(0)
    turtle.forward(50)
def turn_left():
    turtle.seth(180)
    turtle.forward(50)
def turn_up():
    turtle.seth(90)
    turtle.forward(50)
def turn_down():
    turtle.seth(270)
    turtle.forward(50)    
    

    00000000
    
turtle.onkeypress(turn_right,'Right')
turtle.onkeypress(turn_left,'Left')
turtle.onkeypress(turn_up,'Up')
turtle.onkeypress(turn_down,'Down')



turtle.listen()
turtle.done()