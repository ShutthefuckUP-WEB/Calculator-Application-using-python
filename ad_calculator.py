from tkinter import *
import math

root = Tk()
root.title("Advanced Calculator")
root.geometry("360x520")
root.configure(bg="#1e1e1e")
root.resizable(False, False)

expression = ""

equation = StringVar()

# Functions
def press(num):
    global expression
    expression += str(num)
    equation.set(expression)

def equal():
    global expression
    try:
        result = str(eval(expression))
        equation.set(result)
        expression = result
    except:
        equation.set("Error")
        expression = ""

def clear():
    global expression
    expression = ""
    equation.set("")

def square():
    global expression
    try:
        expression = str(eval(expression)**2)
        equation.set(expression)
    except:
        equation.set("Error")

def sqrt():
    global expression
    try:
        expression = str(math.sqrt(eval(expression)))
        equation.set(expression)
    except:
        equation.set("Error")

def percent():
    global expression
    try:
        expression = str(eval(expression)/100)
        equation.set(expression)
    except:
        equation.set("Error")

# Hover effects
def enter(e):
    e.widget['bg']="#505050"

def leave(e):
    e.widget['bg']="#2d2d2d"

# Display
Entry(
    root,
    textvariable=equation,
    font=("Arial",28),
    bg="#252526",
    fg="white",
    bd=0,
    justify="right"
).pack(fill="both", ipadx=8, ipady=25, padx=10, pady=15)

frame = Frame(root,bg="#1e1e1e")
frame.pack()

buttons = [
    ('C',1,0),('√',1,1),('%',1,2),('/',1,3),
    ('7',2,0),('8',2,1),('9',2,2),('*',2,3),
    ('4',3,0),('5',3,1),('6',3,2),('-',3,3),
    ('1',4,0),('2',4,1),('3',4,2),('+',4,3),
    ('x²',5,0),('0',5,1),('.',5,2),('=',5,3)
]

for (text,row,col) in buttons:

    if text=="=":
        cmd=equal
    elif text=="C":
        cmd=clear
    elif text=="√":
        cmd=sqrt
    elif text=="x²":
        cmd=square
    elif text=="%":
        cmd=percent
    else:
        cmd=lambda t=text: press(t)

    b=Button(
        frame,
        text=text,
        width=6,
        height=2,
        font=("Arial",16,"bold"),
        bg="#2d2d2d",
        fg="white",
        bd=0,
        command=cmd,
        activebackground="#606060"
    )

    b.grid(row=row,column=col,padx=6,pady=6)

    b.bind("<Enter>",enter)
    b.bind("<Leave>",leave)

# Keyboard support
def key(event):
    ch=event.char

    if ch in "0123456789+-*/.":
        press(ch)

    elif event.keysym=="Return":
        equal()

    elif event.keysym=="BackSpace":
        global expression
        expression=expression[:-1]
        equation.set(expression)

root.bind("<Key>",key)

root.mainloop()