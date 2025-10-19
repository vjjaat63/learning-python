import turtle
import time

t = turtle.Turtle()

st = []
for i in range(8):
    t.forward(120)
    st.append(t.stamp())
    t.left(45)
    time.sleep(1)

print(st)
time.sleep(2)
t.clearstamps()
    
    
turtle.done()