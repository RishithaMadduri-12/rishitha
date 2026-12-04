import tkinter as tk

w=tk.Tk()
w.title("calculator")
w.geometry("500x600")


l=tk.Label(w,text="a value")
l.grid(row=0,column=0)

l=tk.Label(w,text="b value")
l.grid(row=1,column=0)


entry1=tk.Entry(w)
entry1.grid(row=0,column=1)

entry2=tk.Entry(w)
entry2.grid(row=1,column=1)


def add():
    a=int(entry1.get())
    b=int(entry2.get())
    result.config(text="Result="+str(a+b))

def sub():
    a=int(entry1.get())
    b=int(entry2.get())
    result.config(text="Result="+str(a-b))
def mul():
    a=int(entry1.get())
    b=int(entry2.get())
    result.config(text="Result="+str(a*b))
        
def div():
    a = int(entry1.get())
    b = int(entry2.get())
    result.config(text="Result="+str(a/b))
    

button1=tk.Button(w,text="add",command=add)
button1.grid(row=2,column=0)

button2=tk.Button(w,text="sub",command=sub)
button2.grid(row=2,column=1)
button3=tk.Button(w,text="mul",command=mul)
button3.grid(row=2,column=2)
button4=tk.Button(w,text="div",command=div)
button4.grid(row=2,column=3)

result=tk.Label(w,text="Result=")
result.grid(row=3, column=0, columnspan=2)

w.mainloop()
