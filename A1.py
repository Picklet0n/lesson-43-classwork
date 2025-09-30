from tkinter import *

root = Tk()
root.title("main")
root.geometry("400x300")

def TopLevel():
    Top = Toplevel()
    Top.title("Toplevel")
    Top.geometry("180x180")
    l2 = Label(Top,text = "This is the Top level window")
    l2.pack()

    Top.mainloop()

l = Label(text = "This is the main window")
btn = Button(root,text="Click Here to open another window",command=TopLevel)
l.pack()
btn.pack()
root.mainloop()