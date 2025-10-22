import tkinter as tk
from tkinter import ttk


window = tk.Tk()
window.title("pack")
window.geometry("400x300")

frame1 = ttk.Frame(master=window)
label1 = ttk.Label(master=frame1,text="Label 1",background="red")
label2 = ttk.Label(master=frame1,text="Label 2",background="blue")
label1.pack(side="left",fill="both",expand=True)
label2.pack(side="left",fill="both",expand=True)
frame1.pack(expand=True,fill="both")

label3 = ttk.Label(master=window,text="Label 3",background="yellow")
label3.pack(fill="both",expand=True)

frame2 = ttk.Frame(master=window)

frame21 = ttk.Frame(master=frame2)
b1 = ttk.Button(master=frame21,text="Button 1")
b2 = ttk.Button(master=frame21,text="Button 2")
b3 = ttk.Button(master=frame21,text="Button 3")
b1.pack(fill="both",expand=True)
b2.pack(fill="both",expand=True)
b3.pack(fill="both",expand=True)
frame21.pack(side="left",fill="both",expand=True)
label4 = ttk.Label(master=frame2,text="Label 4 ",background="pink")
label4.pack(side="left",fill="both",expand=True)
frame2.pack(fill="both",expand=True)

window.mainloop()