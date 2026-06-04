from tkinter import *
from time import strftime

root = Tk()
root.title("Digital Clock")
root.geometry("700x300")
root.configure(bg="black")

title = Label(
    root,
    text="DIGITAL CLOCK",
    font=("Arial", 20, "bold"),
    bg="black",
    fg="white"
)
title.pack(pady=10)

def update_time():
    time_string = strftime('%I:%M:%S %p')
    date_string = strftime('%A, %d %B %Y')

    time_label.config(text=time_string)
    date_label.config(text=date_string)

    time_label.after(1000, update_time)

time_label = Label(
    root,
    font=("Arial", 50, "bold"),
    bg="black",
    fg="cyan"
)
time_label.pack()

date_label = Label(
    root,
    font=("Arial", 18),
    bg="black",
    fg="white"
)
date_label.pack(pady=10)

update_time()

root.mainloop()