import tkinter as tk
from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk

ex = tk.Tk()
ex.title('BMI CALCULATOR')
ex.geometry('400x550+50+50')
ex.resizable(False, False)
ex.configure(bg='#E6E6FA')

def BMI():
    try:
        if not Height.get() or not Weight.get():
            raise ValueError("Please enter height and weight.")

        h = float(Height.get())
        w = float(Weight.get())

        if h <= 0 or w <= 0:
            raise ValueError("Height and weight must be greater than Zero. \n Please enter the correct values.")

        m = h / 100
        bmi = round(float(w / m**2), 1)
        label1.config(text=bmi, fg='darkgreen')

        if bmi <= 18.5:
            label2.config(text='UNDERWEIGHT!', fg='#007BFF')
            label3.config(text='Please eat more.\nYour weight is below average.', fg='#004080')

        elif bmi <= 25:
            label2.config(text='NORMAL WEIGHT', fg='#28A745')
            label3.config(text='Your body is in good health.\nKeep it up!', fg='#145214')

        elif bmi <= 35:
            label2.config(text='OVERWEIGHT!', fg='#FFA500')
            label3.config(text='Regulate your food intake.\nEat balanced meals & exercise.', fg='#8B4513')

        else:
            label2.config(text='DANGER!!!', fg='red')
            label3.config(text='Your health is at risk.\nPlease lose some weight ASAP!', fg='#800000')

    except ValueError as e:
        messagebox.showerror("Invalid Input ⚠️", str(e))
        label1.config(text='--', fg='red')
        label2.config(text='')
        label3.config(text='')

ex.iconbitmap("C:/Users/miste/OneDrive/Immagini/Copy of icon.ico")

img = tk.PhotoImage(file=r"G:\My Drive\Copy of top.png")
top_image = ttk.Label(ex, image=img, background='#9370DB')
top_image.place(x=-50, y=-10)

Label(ex, height=18, width=72, bg='#FDEDEC').pack(side=BOTTOM)

ttk.Label(ex, text='Height(cm)', font='arial 15 bold', background='#E6E6FA', foreground='#483D8B').place(x=20, y=100)
ttk.Label(ex, text='Weight(kg)', font='arial 15 bold', background='#E6E6FA', foreground='#483D8B').place(x=270, y=100)

scale = tk.PhotoImage(file=r"G:\My Drive\Copy of scale.png")
Label(ex, image=scale, bg='#FDEDEC').place(x=0, y=285)

current_value = tk.DoubleVar()
current_value2 = tk.DoubleVar()
Height = StringVar()
Weight = StringVar()

base_img = Image.open(r"G:\My Drive\Copy of man.png")

def update_man():
    try:
        h_val = float(Height.get()) if Height.get() else 0
        w_val = float(Weight.get()) if Weight.get() else 0
    except:
        return

    h_val = min(max(h_val, 50), 240)
    w_val = min(max(w_val, 20), 200)

    new_h = int(100 + (h_val / 2))
    new_w = int(50 + (w_val / 4))

    resized = base_img.resize((new_w, new_h))
    photo2 = ImageTk.PhotoImage(resized)
    secondimage.config(image=photo2)
    secondimage.image = photo2
    secondimage.place(x=90 - new_w//2, y=530 - new_h)

def get_current_value():
    return '{:.2f}'.format(current_value.get())

def get_current_value2():
    return '{:.2f}'.format(current_value2.get())

def slider1_change(event):
    Height.set(get_current_value())
    update_man()

def slider2_change(event):
    Weight.set(get_current_value2())
    update_man()

style = ttk.Style()
style.configure('TScale', background='#E6E6FA')

slider1 = ttk.Scale(ex, from_=0, to=240, orient='horizontal', style='TScale',
                    command=slider1_change, variable=current_value)
slider1.place(x=80, y=245)

slider2 = ttk.Scale(ex, from_=0, to=200, orient='horizontal', style='TScale',
                    command=slider2_change, variable=current_value2)
slider2.place(x=290, y=245)

height = Entry(ex, textvariable=Height, width=7, font='arial 40 bold',
               bg='#D8BFD8', fg='black', bd=0, justify=CENTER)
height.place(x=-10, y=150)
Height.set(get_current_value())

weight = Entry(ex, textvariable=Weight, width=7, font='arial 40 bold',
               bg='#FFB6C1', fg='black', bd=0, justify=CENTER)
weight.place(x=210, y=150)
Weight.set(get_current_value2())

man = ImageTk.PhotoImage(base_img)
secondimage = tk.Label(ex, image=man, bg='#FDEDEC')
secondimage.place(x=55, y=550)

Button(ex, text='View Report', width=15, height=2,
       font='arial 10 bold', bg='#9370DB', fg='white',
       activebackground='#6A0DAD', activeforeground='white',
       command=BMI).place(x=240, y=285)

label1 = Label(ex, font='arial 30 bold', bg='#FDEDEC', fg='#006400')
label1.place(x=100, y=285)

label2 = Label(ex, font='arial 20 bold', bg='#FDEDEC', fg='#483D8B')
label2.place(x=140, y=390)

label3 = Label(ex, font='arial 10 bold', bg='#FDEDEC', fg='black', justify=CENTER)
label3.place(x=150, y=430)

Button(ex, text='EXIT', width=10, height=1,
       font='arial 10 bold', bg='#FF6347', fg='white',
       activebackground='#CD5C5C', activeforeground='white',
       command=quit).place(x=290, y=510)

ex.mainloop()
