

# -*- coding: utf-8 -*-
import tkinter as tk
from PIL import Image, ImageTk
from subprocess import call

def reg():
    call(["python", "suspicious_registration.py"])

def log():
    call(["python", "suspicious_login.py"])

root = tk.Tk()
root.configure(background="brown")

w, h = root.winfo_screenwidth(), root.winfo_screenheight()
root.geometry("%dx%d+0+0" % (w, h))
root.title("Suspicious Activity Detection ")

image_path = 'new5.jpg'
try:
    image = Image.open(image_path)
    image = image.resize((1530, 900))
    background_image = ImageTk.PhotoImage(image)
    background_label = tk.Label(root, image=background_image)
    background_label.image = background_image
    background_label.place(x=0, y=70)
except FileNotFoundError:
    print("Background image not found!")

label_l1 = tk.Label(root, text="Suspicious Activity Detection ", font=("Times New Roman", 35, 'bold'),
                    background="#000000", fg="Magenta", width=50, height=2)
label_l1.place(x=0, y=0)

button1 = tk.Button(root, text="LOGIN", command=log, width=14, height=1, font=('times', 20, ' bold '), bg="#FFEBCD", fg="brown")
button1.place(x=20, y=190)

button2 = tk.Button(root, text="REGISTER", command=reg, width=14, height=1, font=('times', 20, ' bold '), bg="#FFEBCD", fg="brown")
button2.place(x=20, y=300)

root.mainloop()

