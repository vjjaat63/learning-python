import tkinter as tk
from tkinter import ttk


def convert():
    miles = input_value.get()
    km = miles*(1.60934)
    output_value.set(km)
    frame2.pack()
    
window = tk.Tk()
window.title("mile to km converter")
window.geometry("400x300")

heading = tk.Label(master=window,text="miles to km converter",font="Roboto 25 bold")
heading.pack()

frame1 = ttk.Frame(master=window)
input_value = tk.DoubleVar()
output_value = tk.DoubleVar()
input_field = ttk.Entry(master=frame1,textvariable=input_value)
button = ttk.Button(master=frame1,text="Convert",command=convert)

input_field.pack(side="left",padx=10)
button.pack(side="left")
frame1.pack(pady=15)

frame2 = ttk.Frame(master=window)
output_field = ttk.Label(master=frame2,textvariable=output_value)
km_label = ttk.Label(master=frame2,text="km")
output_field.pack(side="left")
km_label.pack(side="left")

tk.mainloop()