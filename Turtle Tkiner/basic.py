# ==============================================================
#  🐢  TURTLE + TKINTER PROGRAMS REFERENCE
#  Covers: Shapes, Loops, GUI, Events, Drawing, Animation
#  Each program is self-contained
# ==============================================================

# ==============================================================
# 1️⃣ Draw Geometric Shapes (Square, Triangle, Circle)
# ==============================================================
import turtle

t = turtle.Turtle()
t.pensize(3)
t.speed(5)

# Square
for i in range(4):
    t.forward(100)
    t.right(90)

# Triangle
t.penup()
t.goto(-150, 0)
t.pendown()
for i in range(3):
    t.forward(100)
    t.left(120)

# Circle
t.penup()
t.goto(150, 0)
t.pendown()
t.circle(50)

turtle.done()
# ==============================================================


# ==============================================================
# 2️⃣ Spiral Pattern
# ==============================================================
import turtle
t = turtle.Turtle()
t.speed(10)
t.pencolor("blue")

for i in range(100):
    t.forward(i * 3)
    t.right(45)

turtle.done()
# ==============================================================


# ==============================================================
# 3️⃣ Star Pattern
# ==============================================================
import turtle

t = turtle.Turtle()
t.color("orange")
t.begin_fill()
for i in range(5):
    t.forward(100)
    t.right(144)
t.end_fill()

turtle.done()
# ==============================================================


# ==============================================================
# 4️⃣ Smiley Face
# ==============================================================
import turtle

t = turtle.Turtle()
t.speed(8)

# Face
t.penup()
t.goto(0, -100)
t.pendown()
t.circle(100)

# Eyes
for x in [-35, 35]:
    t.penup()
    t.goto(x, 50)
    t.pendown()
    t.circle(10)

# Smile
t.penup()
t.goto(-40, -20)
t.pendown()
t.setheading(-60)
t.circle(50, 120)

turtle.done()
# ==============================================================


# ==============================================================
# 5️⃣ Flower Pattern
# ==============================================================
import turtle

t = turtle.Turtle()
t.color("red")
t.speed(10)

for i in range(36):
    t.circle(100)
    t.right(10)

turtle.done()
# ==============================================================


# ==============================================================
# 6️⃣ Tkinter Buttons to Control Turtle
# ==============================================================
import turtle
import tkinter as tk

t = turtle.Turtle()
screen = turtle.Screen()

def move_forward():
    t.forward(50)

def turn_left():
    t.left(45)

def turn_right():
    t.right(45)

root = tk.Tk()
root.title("Turtle Control Buttons")

tk.Button(root, text="Forward", command=move_forward).pack()
tk.Button(root, text="Left", command=turn_left).pack()
tk.Button(root, text="Right", command=turn_right).pack()

root.mainloop()
# ==============================================================


# ==============================================================
# 7️⃣ Random Color Spiral
# ==============================================================
import turtle, random

t = turtle.Turtle()
t.speed(0)
colors = ["red", "green", "blue", "orange", "purple", "pink"]

for i in range(100):
    t.color(random.choice(colors))
    t.forward(i * 2)
    t.right(45)

turtle.done()
# ==============================================================


# ==============================================================
# 8️⃣ Digital Clock using Tkinter
# ==============================================================
import tkinter as tk
import time

root = tk.Tk()
root.title("Digital Clock")

label = tk.Label(root, font=('Arial', 40), bg='black', fg='lime')
label.pack()

def update_time():
    current = time.strftime("%H:%M:%S")
    label.config(text=current)
    label.after(1000, update_time)

update_time()
root.mainloop()
# ==============================================================


# ==============================================================
# 9️⃣ Draw Using Mouse Drag (Turtle)
# ==============================================================
import turtle

t = turtle.Turtle()
t.shape("circle")
t.pensize(2)

def draw(x, y):
    t.ondrag(None)
    t.goto(x, y)
    t.ondrag(draw)

t.ondrag(draw)
turtle.done()
# ==============================================================


# ==============================================================
# 🔟 Simple Tkinter Drawing App
# ==============================================================
import tkinter as tk

root = tk.Tk()
root.title("Simple Drawing App")

canvas = tk.Canvas(root, width=400, height=300, bg="white")
canvas.pack()

def draw(event):
    x, y = event.x, event.y
    r = 3
    canvas.create_oval(x-r, y-r, x+r, y+r, fill="black")

canvas.bind("<B1-Motion>", draw)
root.mainloop()
# ==============================================================

# ==================== END OF PROGRAM FILE =====================
