from tkinter import *

window = Tk()
window.title('Tkinter sample window')
window.geometry('300x300')
greeting =Label(text="hello user",fg='black',bg='white')
button=Button(text="click me",bg="black",fg='white')
entry=Entry(fg="yellow",bg='blue',width=50)
greeting.pack()
button.pack()
entry.pack()
window.mainloop()