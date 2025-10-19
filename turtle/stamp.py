import turtle
import time

t = turtle.Turtle()

loc = []
st = []
for i in range(8):
    loc.append((t.xcor(),t.ycor()))
    t.forward(120)
    st.append(t.stamp())
    t.left(45)
    # time.sleep(1)

print(st)
time.sleep(2)
# t.clearstamps() # clear all at once

t.penup()
for st_id, pos in zip(st, loc):
    t.goto(pos[0], pos[1])  # go to the stamp position
    t.dot(10, "red")         # draw dot first
    t.clearstamp(st_id)   # then clear the stamp

    

t.home()
    
    
turtle.done()