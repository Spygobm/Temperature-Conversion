import tkinter as tk
import tkinter.font as font
from tkinter import messagebox

def conversion():
    cel = celcius_entry.get()
    print(f"The result is {cel.isdigit()}")
    if cel.isdigit():
        cel = int(cel)
        fah = cel * 9/5 + 32
        messagebox.showinfo("farenheit",f"{cel} in Celcius is {fah} in Farenheit")
    else:
        messagebox.showerror("Invalid Information","This Information Is Invalid")



window = tk.Tk()
window.title("Celcius To Fahrenheit Converter")
window.geometry("400x300")

title = tk.Label(window,text = "Celsius -> Fahrenheit",font = ("Helvetica",20))
title.pack()

celcius =tk.Label(window,text = "Enter number in Celcius",font = (13))
celcius.place(x = 5,y = 50)

celcius_entry = tk.Entry(window,font = (13))
celcius_entry.place(x = 175,y = 50)

submit_button = tk.Button(window,text = "Submit",command = conversion)
submit_button.place(x = 150,y = 200)

window.mainloop()