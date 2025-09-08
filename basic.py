from tkinter import *
from datetime import date
window=Tk()
window.title("Rehaan window")
window.geometry("350x400")
l1=Label(text="hello everyone",bg="blue",fg="white")
l2=Label(text="please enter your proper name",bg="green",fg="white")
e1=Entry()
t=Text(height=3)
def display():
    name=e1.get()
    Message="welocme to the aplication\n todays date is "
    m1="hello"+name+"\n"
    t.insert(END,m1)
    t.insert(END,Message)
    t.insert(END,date.today())
b=Button(text="click me",command=display,bg="red",fg="purple")
l1.pack()
l2.pack()
e1.pack()
b.pack()
t.pack()
window.mainloop()
