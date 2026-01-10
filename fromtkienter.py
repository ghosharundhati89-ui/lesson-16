from tkinter import *
root=Tk()
root.geometry("400x300")
root.title("main")
def topwin():
    top=Toplevel()
    top.geometry("180x100")
    top.title("top window")
    l= Label(top,text="This is toplevel window")
    l.pack()
    top.mainloop()
btn=Button(root,text="Click here to open another window",command=topwin)
btn.pack()
root.mainloop()    

